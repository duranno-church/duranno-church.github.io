"""행사 사진 검증: 서울방화 예배당 제1회 성경암송대회(2026.11.29) 앨범

사용법:
  LD_LIBRARY_PATH=/workspace/.libs/usr/lib/x86_64-linux-gnu \
    python3 tools/test_banghwa_bible_recitation_album.py [URL] [출력폴더]
  - URL 기본값: https://durannochurch.com/
  - 출력폴더 기본값: /workspace/downloads/두란노교회_최종검증_2026-12-04
"""
import asyncio, json, pathlib, sys
from playwright.async_api import async_playwright

URL = sys.argv[1] if len(sys.argv) > 1 else "https://durannochurch.com/"
OUT = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else "/workspace/downloads/두란노교회_최종검증_2026-12-04")
OUT.mkdir(parents=True, exist_ok=True)
TAG = "실사이트" if URL.startswith("http") else "로컬"
REC_TITLE = "서울방화 예배당 제1회 성경암송대회"
KIMJANG_TITLE = "2026 서울방화 예배당 사랑의 김장 나눔"
TREE_TITLE = "서울방화 예배당 성탄 트리 작업"
ALBUM_ID = "banghwa-bible-recitation-2026-11"


async def main():
    results = []

    def check(name, ok, extra=""):
        results.append((name, ok, extra))

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        errors = []

        # ---------- 데스크톱 ----------
        page = await browser.new_page(viewport={"width": 1440, "height": 1000})
        page.on("pageerror", lambda e: errors.append("pageerror: " + str(e)))
        page.on("console", lambda m: errors.append("console: " + m.text) if m.type == "error" else None)
        await page.goto(URL + "#event-photos")
        await page.wait_for_timeout(2800)
        await page.evaluate("""() => {
          const m = document.getElementById('revivalPopupModal');
          if (m && !m.classList.contains('hidden') && typeof closeRevivalPopup === 'function') closeRevivalPopup();
        }""")
        await page.wait_for_timeout(600)

        ev = await page.evaluate("""() => ({
          opened: !document.getElementById('hubPanel-events').classList.contains('hidden'),
          summary: document.getElementById('eventResultSummary').textContent.trim(),
          cards: document.querySelectorAll('#eventAlbumsGrid > div').length,
          titles: Array.from(document.querySelectorAll('#eventAlbumsGrid h3')).map(h => h.textContent.trim()),
          metas: Array.from(document.querySelectorAll('#eventAlbumsGrid h3 + p')).map(h => h.textContent.trim()),
          badges: Array.from(document.querySelectorAll('#eventAlbumsGrid > div')).map(d => d.querySelector('span')?.textContent.trim()),
          thumbs: document.querySelectorAll('#eventAlbumsGrid button').length,
          countLines: Array.from(document.querySelectorAll('#eventAlbumsGrid > div > div:last-child')).map(d => d.innerText.trim()),
          overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
          imgs: Array.from(document.querySelectorAll('#eventAlbumsGrid img')).map(i => ({ s: (i.currentSrc || i.src).split('/').slice(-2).join('/'), w: i.naturalWidth }))
        })""")
        check(f"[{TAG}] #event-photos 딥링크로 행사 사진 탭 열림", ev["opened"], json.dumps(ev, ensure_ascii=False))
        check(f"[{TAG}] 앨범 3개 · 사진 25장 요약",
              ev["cards"] == 3 and "앨범 3개" in ev["summary"] and "사진 25장" in ev["summary"], ev["summary"])
        check(f"[{TAG}] 앨범 순서(성탄 트리 → 성경암송대회 → 김장)",
              ev["titles"] == [TREE_TITLE, REC_TITLE, KIMJANG_TITLE], json.dumps(ev["titles"], ensure_ascii=False))
        check(f"[{TAG}] 암송대회 날짜·설명",
              any(m.startswith("2026.11.29") and "성경암송대회" in m for m in ev["metas"]), json.dumps(ev["metas"], ensure_ascii=False))
        check(f"[{TAG}] 세 앨범 배지 '서울방화예배당'",
              ev["badges"] == ["서울방화예배당"] * 3, json.dumps(ev["badges"], ensure_ascii=False))
        check(f"[{TAG}] 카드 썸네일 총 14장(2 + 6 + 6, 앨범당 최대 6장)", ev["thumbs"] == 14, str(ev["thumbs"]))
        check(f"[{TAG}] 암송대회 '사진 16장' 표기", any("사진 16장" in c for c in ev["countLines"]), json.dumps(ev["countLines"], ensure_ascii=False))
        check(f"[{TAG}] 카드 썸네일 이미지 모두 로드(14장)", len(ev["imgs"]) == 14 and all(i["w"] > 0 for i in ev["imgs"]),
              json.dumps([i for i in ev["imgs"] if i["w"] == 0], ensure_ascii=False))
        check(f"[{TAG}] 암송대회 썸네일 경로 확인",
              sum(1 for i in ev["imgs"] if "2026-11-29-banghwa-bible-recitation" in i["s"]) == 6,
              json.dumps(ev["imgs"][:4], ensure_ascii=False))
        check(f"[{TAG}] 가로 스크롤 없음", ev["overflow"] <= 0, str(ev["overflow"]))

        await page.screenshot(path=str(OUT / "40_행사사진_성경암송대회_데스크톱.png"))
        await page.evaluate("document.getElementById('hubPanel-events').scrollIntoView({block:'start'})")
        await page.wait_for_timeout(500)
        panel = await page.query_selector("#hubPanel-events")
        await panel.screenshot(path=str(OUT / "41_행사사진_성경암송대회_앨범패널_데스크톱.png"))
        card = await page.query_selector(f"#eventAlbumCard-{ALBUM_ID}") or None
        if card:
            await card.screenshot(path=str(OUT / "42_행사사진_성경암송대회_앨범카드_데스크톱.png"))

        # 라이트박스 1 → 2
        await page.evaluate(f"openEventAlbum('{ALBUM_ID}', 0)")
        await page.wait_for_timeout(1000)
        lb = await page.evaluate("""() => {
          const img = document.getElementById('lightboxImg');
          return { open: !document.getElementById('photoLightboxModal').classList.contains('hidden'),
                   counter: document.getElementById('lightboxCounter').textContent.trim(),
                   badge: document.getElementById('lightboxBadge').textContent.trim(),
                   title: document.getElementById('lightboxTitle').textContent.trim(),
                   caption: document.getElementById('lightboxCaption').textContent.trim(),
                   w: img.naturalWidth, h: img.naturalHeight };
        }""")
        await page.screenshot(path=str(OUT / "43_행사사진_성경암송대회_라이트박스_01.png"))
        check(f"[{TAG}] 크게 보기 1/16 · 제목 · 캡션",
              lb["open"] and lb["counter"] == "1 / 16" and REC_TITLE in lb["badge"]
              and lb["title"] == "암송대회 안내 화면 앞에 선 성도" and "서울방화예배당" in lb["caption"],
              json.dumps(lb, ensure_ascii=False))
        check(f"[{TAG}] 라이트박스 실제 사진(1200×1600)", lb["w"] == 1200 and lb["h"] == 1600, f"{lb['w']}x{lb['h']}")
        await page.evaluate("stepLightbox(1)")
        await page.wait_for_timeout(900)
        lb2 = await page.evaluate("""() => ({ counter: document.getElementById('lightboxCounter').textContent.trim(),
                                              title: document.getElementById('lightboxTitle').textContent.trim(),
                                              w: document.getElementById('lightboxImg').naturalWidth,
                                              h: document.getElementById('lightboxImg').naturalHeight })""")
        check(f"[{TAG}] 좌우 넘기기 2/16 (가로 사진 1600×1200)",
              lb2["counter"] == "2 / 16" and lb2["title"] == "암송자를 함께 박수하며 지켜본 성도들"
              and lb2["w"] == 1600 and lb2["h"] == 1200, json.dumps(lb2, ensure_ascii=False))
        await page.screenshot(path=str(OUT / "44_행사사진_성경암송대회_라이트박스_02.png"))
        await page.evaluate("closeModal('photoLightboxModal')")
        await page.wait_for_timeout(400)

        # 예배당 필터에서도 보이는지
        await page.evaluate("""() => {
          const b = Array.from(document.querySelectorAll('#eventCampusFilters button')).find(x => x.innerText.includes('서울방화'));
          if (b) b.click();
        }""")
        await page.wait_for_timeout(700)
        f = await page.evaluate("""() => ({ cards: document.querySelectorAll('#eventAlbumsGrid > div').length,
                                            titles: Array.from(document.querySelectorAll('#eventAlbumsGrid h3')).map(h=>h.textContent.trim()) })""")
        check(f"[{TAG}] '서울방화' 필터에 앨범 3개 유지", f["cards"] == 3 and REC_TITLE in f["titles"], json.dumps(f, ensure_ascii=False))
        await page.evaluate("""() => {
          const b = Array.from(document.querySelectorAll('#eventCampusFilters button')).find(x => x.innerText.trim() === '전체');
          if (b) b.click();
        }""")
        await page.wait_for_timeout(500)

        # ---------- 모바일 ----------
        m = await browser.new_page(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
        merr = []
        m.on("pageerror", lambda e: merr.append(str(e)))
        await m.goto(URL + "#event-photos")
        await m.wait_for_timeout(2500)
        await m.evaluate("""() => {
          const pm = document.getElementById('revivalPopupModal');
          if (pm && !pm.classList.contains('hidden') && typeof closeRevivalPopup === 'function') closeRevivalPopup();
        }""")
        await m.wait_for_timeout(500)
        me = await m.evaluate("""() => ({
          cards: document.querySelectorAll('#eventAlbumsGrid > div').length,
          thumbs: document.querySelectorAll('#eventAlbumsGrid button').length,
          imgs: Array.from(document.querySelectorAll('#eventAlbumsGrid img')).map(i => i.naturalWidth),
          overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth
        })""")
        check(f"[{TAG}] 모바일: 카드 3개 · 썸네일 14장 · 가로 스크롤 없음",
              me["cards"] == 3 and me["thumbs"] == 14 and me["overflow"] <= 0, json.dumps(me, ensure_ascii=False))
        check(f"[{TAG}] 모바일 썸네일 이미지 모두 로드", len(me["imgs"]) == 14 and all(w > 0 for w in me["imgs"]), str(me["imgs"]))
        await m.evaluate("document.getElementById('hubPanel-events').scrollIntoView({block:'start'})")
        await m.wait_for_timeout(400)
        await m.screenshot(path=str(OUT / "45_행사사진_성경암송대회_모바일_390.png"))
        mp = await m.query_selector("#hubPanel-events")
        await mp.screenshot(path=str(OUT / "46_행사사진_성경암송대회_앨범패널_모바일_390.png"))

        real_errors = [x for x in errors if "favicon" not in x]
        check(f"[{TAG}] JS 오류 없음", len(real_errors) == 0 and len(merr) == 0, "; ".join((real_errors + merr)[:3]))

        await browser.close()

    bad = [r for r in results if not r[1]]
    for name, ok, extra in results:
        print(("PASS " if ok else "FAIL ") + name + ((" | " + extra) if (extra and not ok) else ""))
    print(f"\n{len(results) - len(bad)}/{len(results)} 통과")
    return 1 if bad else 0


sys.exit(asyncio.run(main()))
