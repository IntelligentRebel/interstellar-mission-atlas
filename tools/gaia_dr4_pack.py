"""Builds the Gaia DR4 data pack of Interstellar Mission Atlas.

Run once, on a computer with Internet access:

    py tools/gaia_dr4_pack.py            (Windows)
    python3 tools/gaia_dr4_pack.py       (macOS, Linux)

Python 3.8+ and nothing else: only the standard library is used.

It asks the ESA Gaia archive (https://gea.esac.esa.int) for two things:
  1. every star of Gaia DR4 with a parallax of at least 10 mas (within about 100 pc,
     326 light-years) measured to 10 % or better, with proper motions and radial velocity;
  2. the Gaia DR4 exoplanet candidate catalogue (gaiadr4.gaia_exoplanet_candidates),
     with each host's position.
and writes, in a data/ folder (next to the script, or the repository's data/ folder):
  data/gaia-dr4-nearby.csv.gz    the stars, rounded and compressed (about 10 MB)
  data/gaia-dr4-planets.csv.gz   the exoplanet candidates, all columns
  data/gaia-dr4-schema.txt       the columns found, for the record

Options: --login   log in with a free ESA account (much longer query times)
         --force   download the exoplanet candidates again

The archive can be slow in the weeks after a data release: the star query can take
from a few minutes to an hour. Leave it running; it prints a dot every 30 seconds.
If the archive answers "too many requests" (HTTP 429), the script waits and tries
again by itself, for about an hour and a half, before giving up.
Gaia data: ESA/Gaia/DPAC, CC BY-SA 3.0 IGO.
"""
import csv, datetime, getpass, gzip, http.cookiejar, io, os, re, sys, time, urllib.error, urllib.parse, urllib.request

TAP = 'https://gea.esac.esa.int/tap-server/tap'
HERE = os.path.dirname(os.path.abspath(__file__))
# Inside the repository (tools/), write to its data/ folder; anywhere else, to a data/ folder next to the script.
OUT = os.path.join(os.path.dirname(HERE) if os.path.basename(HERE) == 'tools' else HERE, 'data')
OPENER = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
UA = {'User-Agent': 'interstellar-mission-atlas-pack/1.0 (+https://github.com/IntelligentRebel/interstellar-mission-atlas)'}

# Columns of the star pack, in order, with the number of decimals kept.
STAR_COLUMNS = [
    ('source_id', None), ('ra', 7), ('dec', 7), ('parallax', 4), ('parallax_error', 4),
    ('pmra', 3), ('pmdec', 3), ('radial_velocity', 2), ('radial_velocity_error', 2),
    ('phot_g_mean_mag', 3), ('phot_bp_mean_mag', 3), ('phot_rp_mean_mag', 3), ('ruwe', 2),
]
REQUIRED = {'source_id', 'ra', 'dec', 'parallax', 'parallax_error'}
MIN_PARALLAX = 10.0      # mas: 100 pc
MIN_PARALLAX_SNR = 10.0  # parallax / parallax_error


def say(*a):
    print(*a, flush=True)


def plain(html):
    """Readable text of an HTML error page."""
    html = re.sub(r'(?s)<!\[CDATA\[(.*?)\]\]>', r'\1', html)
    text = re.sub(r'(?is)<(script|style).*?</\1>', ' ', html)
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', text)).strip()[-3000:]


def http(url, data=None, timeout=300, tries=14):
    body = urllib.parse.urlencode(data).encode() if data is not None else None
    req = urllib.request.Request(url, data=body, headers=UA)
    for attempt in range(1, tries + 1):
        try:
            with OPENER.open(req, timeout=timeout) as r:
                raw = r.read()
                return (raw if raw[:2] != b'\x1f\x8b' else gzip.decompress(raw)), r.geturl()
        except urllib.error.HTTPError as e:
            msg = plain(e.read().decode('utf-8', 'replace'))
            # 429 = too many requests (the archive is saturated after a release), 5xx = temporary failure.
            if (e.code == 429 or e.code >= 500) and attempt < tries:
                try:
                    wait = int(e.headers.get('Retry-After') or 0)
                except ValueError:
                    wait = 0
                wait = max(wait, min(600, 60 * attempt))
                say('  archive busy (HTTP %d), try %d/%d in %d min %02d s' % (e.code, attempt + 1, tries, wait // 60, wait % 60))
                time.sleep(wait)
                continue
            raise SystemExit('The Gaia archive refused the request (HTTP %d): %s' % (e.code, msg))
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            if attempt < tries:
                say('  network problem (%s), new try in %d s' % (e, 30 * attempt))
                time.sleep(30 * attempt)
                continue
            raise SystemExit('Cannot reach the Gaia archive: %s' % e)


def sync(query):
    raw, _ = http(TAP + '/sync', {'REQUEST': 'doQuery', 'LANG': 'ADQL', 'FORMAT': 'csv', 'QUERY': query})
    return list(csv.reader(io.StringIO(raw.decode('utf-8'))))


class TooSlow(Exception):
    """The archive's time limit per query was reached (60 s for anonymous users when busy)."""


def login():
    """Optional: a free ESA Cosmos account gives much longer query times. Nothing is stored."""
    say('Gaia archive login (free account: https://www.cosmos.esa.int/web/gaia-users/register)')
    user = input('  user name: ').strip()
    pwd = getpass.getpass('  password (not shown): ')
    try:
        http(TAP + '/login', {'username': user, 'password': pwd}, timeout=60, tries=3)
    except SystemExit as e:
        raise SystemExit('Login refused: %s' % e)
    say('  logged in')


MAXREC = 2000000  # ask for every row: the archive's default cap is 50,000


def run_async(query, label):
    say('%s: query sent to the Gaia archive' % label)
    _, job = http(TAP + '/async', {'REQUEST': 'doQuery', 'LANG': 'ADQL', 'FORMAT': 'csv', 'PHASE': 'RUN', 'MAXREC': str(MAXREC), 'QUERY': query})
    job = job.rstrip('/')
    if '/async/' not in job:
        raise SystemExit('Unexpected answer from the archive (no job address): ' + job)
    start = time.time()
    while True:
        phase = http(job + '/phase', timeout=60)[0].decode().strip()
        # (each poll is one light request; the archive tolerates one every 30 s)
        if phase == 'COMPLETED':
            break
        if phase in ('ERROR', 'ABORTED'):
            err = plain(http(job + '/error', timeout=60)[0].decode('utf-8', 'replace'))
            if re.search(r'execution time|timeout|time limit|cancel', err, re.I):
                raise TooSlow(err)
            # The archive repeats the whole query first: the reason is at the end.
            raise SystemExit('%s: the archive stopped the query (%s): ...%s' % (label, phase, err[-500:]))
        if time.time() - start > 4 * 3600:
            raise SystemExit('%s: still running after 4 hours; try again later. Job: %s' % (label, job))
        print('.', end='', flush=True)
        time.sleep(30)
    say('\n%s: done in %d min, downloading' % (label, (time.time() - start) // 60))
    raw, _ = http(job + '/results/result', timeout=1800)
    rows = list(csv.reader(io.StringIO(raw.decode('utf-8'))))
    say('%s: %d rows' % (label, len(rows) - 1))
    return rows


def capped(n):
    # The archive silently stops at its row limit (50,000 by default): a round count means "maybe more".
    return n >= 20000 and n % 10000 == 0


def columns(table):
    rows = sync("SELECT column_name FROM tap_schema.columns WHERE table_name = '%s'" % table)
    return [r[0].strip().lower() for r in rows[1:] if r]


def rounded(value, decimals):
    if value is None or value.strip() == '' or value.strip().lower() in ('null', 'nan'):
        return ''
    if decimals is None:
        return value.strip()
    x = round(float(value), decimals)
    s = ('%.*f' % (decimals, x)).rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


def main():
    os.makedirs(OUT, exist_ok=True)
    if '--login' in sys.argv:
        login()
    today = datetime.date.today().isoformat()
    say('Gaia DR4 pack for Interstellar Mission Atlas -> ' + OUT)

    # 1. Check what the archive really publishes before asking for it.
    star_cols = columns('gaiadr4.gaia_source')
    if not star_cols:
        raise SystemExit('The table gaiadr4.gaia_source is not visible in the archive yet.')
    missing = REQUIRED - set(star_cols)
    if missing:
        raise SystemExit('gaiadr4.gaia_source lacks required columns: ' + ', '.join(sorted(missing)))
    keep = [(c, d) for c, d in STAR_COLUMNS if c in star_cols]
    try:
        idx = [r[0].strip().lower() for r in sync("SELECT column_name FROM tap_schema.columns WHERE table_name = 'gaiadr4.gaia_source' AND indexed = 1")[1:] if r]
        say('Indexed columns of gaia_source: ' + (', '.join(idx) or 'none listed'))
    except SystemExit:
        idx = []
    epoch_col = 'ref_epoch' in star_cols
    planet_cols = columns('gaiadr4.gaia_exoplanet_candidates')

    # 2. Stars within 100 pc.
    # Written as an expression on purpose: a condition on the indexed parallax_over_error column
    # makes the archive scan hundreds of millions of rows; this way it walks the parallax index only.
    where = 'parallax >= %g AND parallax >= %g * parallax_error' % (MIN_PARALLAX, MIN_PARALLAX_SNR)
    select = 'SELECT %s%s FROM gaiadr4.gaia_source WHERE %s' % (
        ', '.join(c for c, _ in keep), ', ref_epoch' if epoch_col else '', where)
    # Parallax bands of equal volume (about 20,000 stars each): the archive indexes parallax,
    # so each band is a quick look-up instead of a scan of 2 billion rows. A band that takes too
    # long, or whose answer looks capped, is cut in two.
    n = 16
    edges = [MIN_PARALLAX * (n / k) ** (1 / 3) for k in range(n, 0, -1)] + [1e6]
    todo = list(zip(edges[:-1], edges[1:]))
    head, rows, done = None, [], 0
    while todo:
        lo, hi = todo.pop(0)
        label = 'Stars, parallax %.2f-%s mas' % (lo, '%.2f' % hi if hi < 1e6 else 'max')
        try:
            part = run_async('%s AND parallax >= %.6f AND parallax < %.6f' % (select, lo, hi), label)
        except TooSlow:
            part = None
        if part is None or capped(len(part) - 1):
            top = hi if hi < 1e6 else max(lo * 4, 2000)
            if top - lo < 0.002:
                raise SystemExit('A tiny parallax band is still too slow for the archive. Try later, or run with --login '
                                 '(free ESA account, much longer query times). Nothing written.')
            mid = (lo * top) ** 0.5 if top / lo > 1.5 else (lo + top) / 2
            say('  %s: splitting this band' % ('too slow' if part is None else '%d rows looks like a cap' % (len(part) - 1)))
            todo[:0] = [(lo, mid), (mid, hi)]
            continue
        head = head or [h.strip().lower() for h in part[0]]
        rows.extend(part[1:])
        done += 1
        say('  %d stars so far' % len(rows))
    rows.insert(0, head)
    head = [h.strip().lower() for h in rows[0]]
    ix = [head.index(c) for c, _ in keep]
    epochs = {}
    if epoch_col:
        e = head.index('ref_epoch')
        for r in rows[1:]:
            if len(r) > e and r[e]:
                epochs[r[e]] = epochs.get(r[e], 0) + 1
    epoch = max(epochs, key=epochs.get) if epochs else 'unknown'
    path = os.path.join(OUT, 'gaia-dr4-nearby.csv.gz')
    n = 0
    with gzip.open(path, 'wt', encoding='utf-8', newline='', compresslevel=9) as f:
        f.write('# Gaia DR4 nearby stars for Interstellar Mission Atlas. ESA/Gaia/DPAC, CC BY-SA 3.0 IGO.\n')
        f.write('# table=gaiadr4.gaia_source; selection=%s; ref_epoch=%s; built=%s\n' % (where, epoch, today))
        w = csv.writer(f, lineterminator='\n')
        w.writerow([c for c, _ in keep])
        for r in rows[1:]:
            if len(r) < len(head):
                continue
            w.writerow([rounded(r[i], d) for i, (_, d) in zip(ix, keep)])
            n += 1
    say('Stars: %d rows, %.1f MB -> %s' % (n, os.path.getsize(path) / 1e6, path))
    if len(epochs) > 1:
        say('  note: several reference epochs found: %s' % epochs)

    # 3. Exoplanet candidates, all columns, with the host's position.
    ppath = os.path.join(OUT, 'gaia-dr4-planets.csv.gz')
    if os.path.exists(ppath) and '--force' not in sys.argv:
        say('Exoplanet candidates: %s already there, kept (add --force to download again).' % ppath)
    elif planet_cols:
        host = 'source_id' in planet_cols
        query = ('SELECT c.*, g.ra AS host_ra, g.dec AS host_dec, g.parallax AS host_parallax, '
                 'g.phot_g_mean_mag AS host_g FROM gaiadr4.gaia_exoplanet_candidates AS c '
                 'LEFT JOIN gaiadr4.gaia_source AS g ON g.source_id = c.source_id') if host else \
            'SELECT * FROM gaiadr4.gaia_exoplanet_candidates'
        prow = run_async(query, 'Exoplanet candidates')
        if capped(len(prow) - 1):
            say('  warning: %d rows looks like a cap' % (len(prow) - 1))
        with gzip.open(ppath, 'wt', encoding='utf-8', newline='', compresslevel=9) as f:
            f.write('# Gaia DR4 exoplanet candidates (gaiadr4.gaia_exoplanet_candidates). ESA/Gaia/DPAC, CC BY-SA 3.0 IGO. built=%s\n' % today)
            csv.writer(f, lineterminator='\n').writerows(prow)
        say('Exoplanet candidates: %d rows -> %s' % (len(prow) - 1, ppath))
    else:
        say('Exoplanet candidates: table gaiadr4.gaia_exoplanet_candidates not visible, skipped.')

    with open(os.path.join(OUT, 'gaia-dr4-schema.txt'), 'w', encoding='utf-8') as f:
        f.write('built %s\nref_epoch %s\n\ngaiadr4.gaia_source (%d columns)\n%s\n\ngaiadr4.gaia_exoplanet_candidates (%d columns)\n%s\n' % (
            today, epoch, len(star_cols), ', '.join(star_cols), len(planet_cols), ', '.join(planet_cols)))
    say('Done. Files are in ' + OUT)


if __name__ == '__main__':
    main()
