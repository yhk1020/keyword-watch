"""keyword_watch - 缃戦〉鍏抽敭瀛楃洃鎺?
鐩寚瀹氱綉椤碉紝鍏抽敭瀛楀嚭鐜板嵆璁板綍鏃ュ織骞跺搷閾冦€?
鐢ㄦ硶: python keyword_watch.py urls.txt [闂撮殧绉?榛樿300]
urls.txt 姣忚: 缃戝潃|鍏抽敭瀛?,鍏抽敭瀛?
"""
import sys, time, datetime, winsound
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
LOG = "hits.log"


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=15) as r:
        return r.read().decode("utf-8", errors="ignore").lower()


def log(msg):
    line = "%s %s" % (datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), msg)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)

def check(targets):
    for url, words in targets:
        try:
            html = fetch(url)
        except Exception as e:
            log("FETCH-FAIL %s %s" % (url, e))
            continue
        for w in words:
            if w in html:
                log("HIT %s [%s]" % (url, w))
                try:
                    winsound.Beep(880, 600)
                except Exception:
                    pass


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "urls.txt"
    interval = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    targets = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            url, _, words = line.partition("|")
            targets.append((url.strip(), [w.strip().lower() for w in words.split(",") if w.strip()]))
    log("WATCH-START %d targets, every %ds" % (len(targets), interval))
    while True:
        check(targets)
        time.sleep(interval)


if __name__ == "__main__":
    main()
