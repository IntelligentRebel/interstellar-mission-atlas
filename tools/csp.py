"""Keeps the Content-Security-Policy of index.html in step with its inline scripts.

index.html only runs inline scripts whose SHA-256 hash is listed in its CSP (script-src).
Any edit to a script changes its hash, and the browser then refuses to run it.

    py tools/csp.py index.html          check only: prints "match" or "DIFF", exit code 1 on DIFF
    py tools/csp.py index.html --fix    rewrites the hashes in place

(Use "python3" instead of "py" outside Windows.)
"""
import base64, hashlib, re, sys


def hashes(html):
    scripts = re.findall(r'<script(?![^>]*type=)[^>]*>(.*?)</script>', html, flags=re.S)
    return ["'sha256-" + base64.b64encode(hashlib.sha256(x.encode('utf-8')).digest()).decode() + "'" for x in scripts]


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    path = sys.argv[1]
    html = open(path, encoding='utf-8').read().replace('\r\n', '\n')
    current = re.search(r"script-src ([^;]*);", html).group(1)
    computed = hashes(html)
    if current.split() == computed:
        print('match:', len(computed), 'inline scripts')
        return 0
    if '--fix' in sys.argv:
        html = html.replace('script-src ' + current + ';', 'script-src ' + ' '.join(computed) + ';', 1)
        with open(path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(html)
        print('fixed:', len(computed), 'hashes written')
        return 0
    print('DIFF: the CSP no longer matches the scripts. Run: py tools/csp.py', path, '--fix')
    return 1


if __name__ == '__main__':
    sys.exit(main())
