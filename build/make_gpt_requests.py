# -*- coding: utf-8 -*-
"""표지·장면 그림 GPT 요청 꾸러미 (꼬마(chibi) 픽셀아트) — 부마다 표지 1장 + 장면 2~3장.

    python3 build/make_gpt_requests.py   → docs/gpt_jobs.jsonl
    python3 <gpt-image-guide>/scripts/pack_jobs.py docs/gpt_jobs.jsonl docs/gpt_refs <zip> --title "..."
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = {
    "haru": ("refs/haru_sheet.png", "Haru (model): long straight pink hair with navy-blue streaks and a thick navy streak down the center of the bangs, "
             "two round hair buns on top of the head, a small ahoge, big bright blue eyes; lavender hoodie under an open white lab coat, rolled-up jeans, lavender sneakers"),
    "sia": ("refs/sia_sheet.png", "Sia (model): waist-length straight jet-black hair with side-swept bangs, calm gray eyes, small silver drop earrings, "
            "no hair accessories; charcoal-black maid dress with a long white frilled apron"),
    "moa": ("refs/moa_sheet.png", "Moa (model): waist-length ash-beige hair with wavy ends and neat bangs, round amber eyes, a white frilled headband and a thin "
            "white ribbon over her left ear; white shirt with a plaid bow, camel knit cardigan, white frilled apron"),
    "teacher": ("refs/teacher_sheet_pixel.png", "the drawing teacher (model, a woman in her late thirties): chin-length dark navy bob, a yellow pencil tucked "
                "behind her left ear, gray eyes, sleeves-rolled gray work shirt, dark slim trousers"),
    "doctor": ("refs/doctor_sheet.png", "the Professor (chief director, adult man): dark charcoal spiky hair with a white streak at the front, a small low "
               "ponytail, very thick black eyebrows, round glasses, white lab coat over a black vest and black tie"),
    "bot": ("refs/jupanbot_ref_genspark_v0.png", "the Abacus Bot (camera director): a boxy beige retro computer robot with a green screen face showing a simple "
            "expression, a thin antenna, gray arms and tank treads, a small wooden abacus hanging at its side"),
    "fly": ("refs/fruitfly_sprites_6.png", "the Fruit Fly (cinematographer): a small cartoon fruit fly with large glossy red eyes, a dark blue retro helmet "
            "with a yellow stripe and colorful dangling cables, a tiny white lab coat, translucent wings"),
    "x1": ("refs/x1_ref.png", "X1 (wardrobe staff): a cute solid dark navy silhouette with white dot eyes, a long side ponytail with a bright pink bow"),
    "x2": ("refs/x2_ref.png", "X2 (hair and makeup staff): a cute solid dark navy silhouette with white dot eyes, short hair and a round beret"),
    "x3": ("refs/x3_ref.png", "X3 (script supervisor): a very small cute solid dark navy silhouette with white dot eyes and a hood with cat ears"),
}
STYLE = ("Style: detailed 16-bit SNES-era RPG pixel art drawn directly at high resolution with small, dense pixels (faces, hands and props finely "
         "detailed), every character drawn as a cute chibi figure about 2.5 heads tall, thick dark outlines, cheerful comedy mood, bright daytime photo "
         "studio with a white backdrop, soft clean colors.")
RULE = ("All characters are adults (the models are women in their twenties, the drawing teacher is in her late thirties, the Professor is an adult man); "
        "the chibi body is only a pixel-sprite drawing style, faces stay adult (horizontally longer eyes), never childlike.\n"
        "Broadcast-safe, general TV level: everyday clothing, nothing revealing, no nudity, nothing explicit.\n"
        "No school uniforms or school clothing.\n"
        "Not resembling any real person or famous character; no text, letters, numbers or logos anywhere; every screen, board, paper, card and "
        "clapperboard is blank or shows only plain color shapes.")

# (key, page, part, who, scene, alt)
J = [
    ("cover_index", "index.html", "목차 표지", ["doctor", "bot", "fly", "haru", "sia", "moa", "teacher"],
     "Everyone gathered in a bright photo studio for a portrait shoot: the four models pose in the middle, the Professor holds a megaphone, the Abacus Bot "
     "stands behind a camera on a tripod, the Fruit Fly hovers holding a small reflector.",
     "밝은 촬영장에 모인 연구실 식구 — 가운데 모델 넷, 메가폰을 든 박사, 삼각대 카메라 뒤의 주판봇, 반사판을 든 초파리"),
    ("s0_staff", "index.html", "목차 장면 — 스태프 소개", ["x1", "x2", "x3", "fly"],
     "Backstage staff introduction: X1 pushes a clothing rack, X2 holds a makeup brush and a comb, X3 holds a blank clapperboard and a stopwatch, the Fruit "
     "Fly checks a light stand.",
     "무대 뒤 스태프 — 옷걸이를 미는 X1, 빗과 붓을 든 X2, 빈 슬레이트와 초시계를 든 X3, 조명을 살피는 초파리"),
    ("s0_night", "index.html", "목차 장면 — 23시간 촬영", ["x3", "bot", "haru"],
     "Late at night in the studio: a desktop computer glows with a progress bar, X3 watches it with a stopwatch, the Abacus Bot dozes off with a sleepy "
     "screen face, Haru sleeps wrapped in a blanket on a chair.",
     "한밤 촬영장 — 진행 막대가 빛나는 컴퓨터, 초시계를 든 X3, 졸고 있는 주판봇, 담요를 덮고 잠든 하루"),
    ("cover_01", "01_script.html", "1부 표지", ["doctor", "haru", "sia", "moa", "teacher"],
     "The Professor hands out a big script that splits into seven colored cards floating in the air (pose, hair, camera, clothes, face, safety, style shown "
     "only as simple icons: a stick figure, a comb, a camera, a shirt, a smiley, a shield, a paintbrush); the four models catch the cards.",
     "박사가 건넨 대본이 일곱 색 카드(막대 인형·빗·카메라·셔츠·얼굴·방패·붓)로 나뉘어 날고, 모델 넷이 카드를 받는다"),
    ("s1_like_this", "01_script.html", "1부 장면 — '이 그림처럼!'", ["bot", "haru", "moa"],
     "The Abacus Bot shouts with a confident screen face while holding up a blank picture frame, as if saying 'just like this picture'; Haru and Moa look "
     "at each other completely puzzled with question marks above their heads.",
     "빈 액자를 들고 자신만만한 주판봇과, 무슨 말인지 몰라 물음표를 띄운 하루·모아"),
    ("s1_cards", "01_script.html", "1부 장면 — 카드 정리", ["fly", "x3"],
     "The Fruit Fly sorts seven colored blank cards into seven neat columns on a big corkboard, X3 holds a notebook and nods.",
     "코르크판에 일곱 색 빈 카드를 갈래별로 붙이는 초파리와, 수첩을 든 X3"),
    ("cover_02", "02_pose.html", "2부 표지", ["haru", "x1"],
     "Haru copies the pose of a giant colorful stick-figure puppet (colored lines with round joint dots) standing next to her, one hand waving; X1 adjusts "
     "the puppet's arm.",
     "커다란 색 막대 인형의 자세를 따라 하는 하루와, 인형 팔을 맞춰 주는 X1"),
    ("s2_mannequin", "02_pose.html", "2부 장면 — 관절 맞추기", ["x1", "sia"],
     "X1 bends a wooden artist mannequin into a sitting pose while Sia sits on a stool copying it calmly.",
     "나무 관절 인형을 앉은 자세로 꺾는 X1과, 그대로 따라 앉은 시아"),
    ("s2_heads", "02_pose.html", "2부 장면 — 두신 재기", ["bot", "teacher"],
     "The Abacus Bot measures the drawing teacher's height with a stack of round head-sized cardboard circles and its abacus; the teacher looks amused.",
     "머리 크기 동그라미를 쌓아 작화선생의 키를 재는 주판봇과, 재미있어하는 작화선생"),
    ("cover_03", "03_face.html", "3부 표지", ["x2", "haru", "sia", "moa", "teacher"],
     "A makeup station with four mirrors: X2 combs and styles while the four models sit in front of the mirrors, each with her own fixed hairstyle.",
     "거울 넷 앞에 앉은 모델들과 머리를 손질하는 X2"),
    ("s3_headband", "03_face.html", "3부 장면 — 머리띠 소동", ["moa", "x2"],
     "Moa is flustered with blushing cheeks while X2 holds up her white frilled headband with a question mark, as if asking 'keep it or not?'.",
     "흰 프릴 머리띠를 들고 고민하는 X2와, 당황해 얼굴이 붉어진 모아"),
    ("s3_faces", "03_face.html", "3부 장면 — 표정 연습", ["sia"],
     "Sia practices four expressions in front of four small mirrors: a slight smile, a big laugh, surprise and a pout, each reflection shows one face.",
     "작은 거울 넷 앞에서 미소·크게 웃음·놀람·토라짐을 연습하는 시아"),
    ("cover_04", "04_camera.html", "4부 표지", ["bot", "fly", "sia"],
     "The Abacus Bot stands behind a camera on a tripod at exactly eye level; the Fruit Fly holds a big round reflector; Sia poses calmly.",
     "눈높이 삼각대 카메라 뒤의 주판봇, 반사판을 든 초파리, 차분히 포즈를 잡은 시아"),
    ("s4_low", "04_camera.html", "4부 장면 — 바닥에 누운 카메라 감독", ["bot", "doctor", "haru"],
     "The Abacus Bot lies flat on the floor pointing the camera up at Haru for a low-angle shot, the Professor gives a thumbs up.",
     "로우 앵글을 위해 바닥에 누운 주판봇과, 엄지를 든 박사, 위에서 포즈를 잡은 하루"),
    ("s4_light", "04_camera.html", "4부 장면 — 따뜻한 빛, 차가운 빛", ["fly", "moa"],
     "The Fruit Fly switches between a warm orange lamp on the left and a cool blue lamp on the right while Moa stands between them, half warm-lit and "
     "half cool-lit.",
     "왼쪽 주황 조명과 오른쪽 파란 조명을 번갈아 켜는 초파리, 가운데 반씩 물든 모아"),
    ("cover_05", "05_outfit.html", "5부 표지", ["x1", "moa", "teacher"],
     "A big wardrobe rack full of clothes; X1 attaches small blank tags showing fabric swatches; Moa and the teacher browse coats and knits.",
     "옷걸이 가득한 의상실, 천 조각 꼬리표를 다는 X1, 코트와 니트를 고르는 모아와 작화선생"),
    ("s5_young", "05_outfit.html", "5부 장면 — 23살의 작화선생", ["teacher", "x1"],
     "The drawing teacher stares in shock at a full-length mirror: her reflection is her younger self at about 23 (still an adult) wearing a casual cardigan "
     "and pleated skirt; X1 holds the outfit and shrugs.",
     "거울 속 23살의 자기 모습(성인)에 깜짝 놀란 작화선생과, 옷을 든 채 어깨를 으쓱하는 X1"),
    ("s5_check", "05_outfit.html", "5부 장면 — 점검표", ["doctor", "x3"],
     "The Professor inspects a clothing rack through a big magnifying glass while X3 ticks a blank checklist on a clipboard.",
     "돋보기로 옷걸이를 살피는 박사와, 빈 점검표에 표시하는 X3"),
    ("cover_06", "06_style.html", "6부 표지", ["moa", "fly"],
     "Three easels in a row each show a portrait of Moa in a different finish: flat cel shading, soft painterly shading, glossy semi-real shading; the real "
     "Moa poses beside them and the Fruit Fly compares.",
     "이젤 셋에 셀·수채·실사풍으로 그린 모아의 초상, 옆에서 비교하는 초파리"),
    ("s6_steps", "06_style.html", "6부 장면 — 그림자 단계", ["fly"],
     "The Fruit Fly turns a big dial on a control box with three plain color blocks stepping from two shades to five shades.",
     "그림자 단계 다이얼을 돌리는 초파리 — 색 블록이 두 단계에서 다섯 단계로"),
    ("s6_pores", "06_style.html", "6부 장면 — 너무 실사", ["bot", "haru", "sia"],
     "The Abacus Bot proudly shows a blank canvas glowing too brightly (implying 'too photographic'), Haru and Sia step back with shocked faces.",
     "지나치게 사실적인 그림을 자랑하는 주판봇과, 놀라 물러선 하루·시아"),
    ("cover_07", "07_casting.html", "7부 표지", ["doctor", "haru", "sia", "moa", "teacher"],
     "The Professor stands at a big casting board with seven colored zones of blank photo cards; the four models each hold a colored card of their group.",
     "일곱 색 구역의 캐스팅 보드 앞 박사와, 자기 묶음 색 카드를 든 모델 넷"),
    ("s7_lots", "07_casting.html", "7부 장면 — 배역 뽑기", ["haru", "moa", "teacher"],
     "Haru, Moa and the teacher draw colored balls from a box; Haru cheers, Moa smiles, the teacher looks surprised at a costume-colored ball.",
     "상자에서 색 공을 뽑는 하루·모아·작화선생 — 환호, 미소, 코스튬 공에 놀란 표정"),
    ("s7_refs", "07_casting.html", "7부 장면 — 참고 그림 다섯 장", ["x2", "sia"],
     "X2 fans out five blank reference cards like a hand of playing cards (icons only: a face, a palette, a shirt, a camera, a stick figure) in front of Sia.",
     "얼굴·팔레트·셔츠·카메라·막대 인형 아이콘의 빈 카드 다섯 장을 펼쳐 보이는 X2와 시아"),
    ("cover_08", "08_shoot.html", "8부 표지", ["doctor", "bot", "fly"],
     "The Professor, the Abacus Bot and the Fruit Fly stack big colored building blocks in order into a tower (blank blocks, only colors) next to a glowing "
     "computer.",
     "색 블록을 순서대로 쌓아 탑을 만드는 박사·주판봇·초파리, 옆에 빛나는 컴퓨터"),
    ("s8_slow", "08_shoot.html", "8부 장면 — 20분째", ["x3", "fly"],
     "X3 stares at a stopwatch with a sweat drop while a computer progress bar barely moves; the Fruit Fly taps the monitor.",
     "거의 움직이지 않는 진행 막대 앞에서 땀 흘리며 초시계를 보는 X3와, 화면을 두드리는 초파리"),
    ("s8_morning", "08_shoot.html", "8부 장면 — 아침", ["fly", "haru", "sia", "moa", "teacher"],
     "Morning sunlight in the studio: the four models are asleep on sofas and chairs, only the Fruit Fly is awake raising a tiny fist in triumph next to a "
     "finished stack of photos.",
     "아침 햇살의 촬영장 — 소파에서 잠든 모델 넷과, 다 뽑은 사진 더미 옆에서 주먹을 든 초파리"),
    ("cover_09", "09_screening.html", "9부 표지", ["doctor", "bot", "fly", "x1", "x2", "x3"],
     "A small screening room: the staff sit in rows watching a big blank glowing screen, eating popcorn.",
     "작은 시사회장 — 팝콘을 먹으며 빈 큰 화면을 보는 스태프"),
    ("s9_compare", "09_screening.html", "9부 장면 — 나란히 비교", ["haru", "sia", "moa", "teacher"],
     "The four models compare four blank photo prints laid side by side on a long table; Haru points at one and pouts, Sia nods, Moa claps, the teacher thinks.",
     "긴 탁자에 나란히 놓인 빈 사진 넷을 비교하는 모델들 — 토라진 하루, 끄덕이는 시아, 박수 치는 모아, 생각하는 작화선생"),
    ("s9_score", "09_screening.html", "9부 장면 — 채점", ["doctor", "bot"],
     "The Professor holds a clipboard with seven blank star rows and gives a gentle look; the Abacus Bot nervously waits for its score with a sweat drop.",
     "별 일곱 줄 빈 점검표를 든 박사와, 땀 흘리며 점수를 기다리는 주판봇"),
    ("cover_practice", "practice/index.html", "실전 연습장 표지", ["doctor", "bot", "fly", "haru"],
     "An empty director's chair with a megaphone in the center, waiting for the reader; the Professor, the Abacus Bot, the Fruit Fly and Haru wave "
     "invitingly around it.",
     "독자를 기다리는 빈 감독 의자와 메가폰, 둘레에서 손짓하는 박사·주판봇·초파리·하루"),
]


def main():
    out = []
    for key, page, part, who, scene, alt in J:
        first = "Website top cover illustration, wide 16:9." if key.startswith("cover") else "Illustration, wide 16:9."
        refs = [C[w][0] for w in who][:10]
        pics = " ".join(f"Picture {i + 1} is the design reference for {C[w][1].split(' (')[0].split(':')[0]}." for i, w in enumerate(who))
        prompt = "\n".join([first, STYLE, pics + " Use the pictures only for each character's design; do not copy sheet layouts, color swatches or panels.",
                            "Characters: " + " | ".join(C[w][1] for w in who), "Scene: " + scene,
                            "Keep faces, hands and props in the central safe area; plain bright background.", RULE])
        out.append({"key": key, "size": "1536x1024", "refs": refs, "prompt": prompt, "page": page, "part": part, "alt": alt})
    p = os.path.join(ROOT, "docs", "gpt_jobs.jsonl")
    with open(p, "w", encoding="utf-8") as f:
        for j in out:
            f.write(json.dumps(j, ensure_ascii=False) + "\n")
    print(len(out), "jobs →", p)


if __name__ == "__main__":
    main()
