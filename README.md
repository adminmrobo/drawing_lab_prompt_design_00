**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 프롬프트 설계 연구실 00 — 그림 한 장을 일곱 갈래로 읽고, 우리 식구로 다시 찍기

마음에 드는 그림 한 장을 **포즈·머리·카메라와 빛·옷·표정·노출 수위·화풍** 일곱 갈래로 나눠 적고, 그 값으로 프롬프트를 조립해 연구실 식구(하루·시아·모아·작화선생)로 다시 그리는 실전 연습 편입니다. 「프롬프트 스튜디오」 화보 촬영장을 무대로, 총감독 박사·카메라 감독 주판봇·촬영감독 초파리·스태프 X1~X3가 함께합니다.

- 글 · 안상선 ((주)M-Robo 대표) · [저자 소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- 위치: ahnboat.xyz 연구소 서버 rack03 캐릭터 디자인 · 1관 J 프롬프트 설계
- 상태: 해설 페이지 v1.0 공개(2026-12-20) — https://adminmrobo.github.io/drawing_lab_prompt_design_00/

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.vi.html) |
<!-- /i18n:langtable -->

## 지금 볼 수 있는 것
| 무엇 | 위치 |
|---|---|
| 생성 결과 모아 보기 (603장, 묶음별) | [`results/v6/`](results/v6/) |
| 콘텐츠 구성안 (등장인물·9부 구성) | [`docs/CONTENT_PLAN.md`](docs/CONTENT_PLAN.md) |
| 기획안 (분석 카드 일곱 항목, 결정 사항) | [`docs/PLAN.md`](docs/PLAN.md) |

## 만든 방법
1. **분석 카드** — 원본 540장(541장 중 1장 제외)을 일곱 갈래와 배경·소품·인원으로 나눠 적었습니다(`data/cards.tsv`).
2. **묶음과 배역** — 카드 값으로 7묶음으로 나누고 묶음마다 배역을 정했습니다(`build/groups.py`, `data/groups.json`).
   스쿨룩·밝음·거리 → 하루, 스쿨룩·차분·밤·메이드 → 시아, 카페·꽃·마법소녀 → 모아, 오피스·기사·마녀 → 작화선생.
3. **참고 그림의 역할** — 얼굴, 화풍과 샷 크기, 묶음 옷, 앵글, 막대 인형(관절점 17개)을 그림마다 골라 붙였습니다(`refs/`, `results/v6/pose/`).
4. **프롬프트 조립** — `build/make_jobs.py --all --groups`로 603줄을 만들었습니다. 묶음마다 대표 3장(G7은 메이드·마법소녀·기사 1장씩)은 네 명 모두 그려 비교합니다.
5. **로컬 생성** — 회원님 서버(RTX 5060 Ti 16GB)에서 Qwen-Image-2.1, 25단계로 돌렸습니다. 한 장 가운데 값 약 110초, 전체 약 23.8시간(`data/v6/log_21.csv`).

## 그림 표기 원칙
- **로컬에서 만든 그림에는 모두 「로컬 생성 · Qwen-Image-2.1」 라벨을 붙입니다.** 표지·장면 그림(GPT로 만든 꼬마 픽셀아트)과 구분하기 위해서입니다.
- Qwen-Image-2.1은 연구·평가 목적 라이선스(Qwen Research License)이므로 이 저장소의 로컬 생성 그림은 비상업 연구용으로만 씁니다.
- 원본 그림(분석 대상)은 저장소에 싣지 않습니다.
- 모든 등장인물은 성인입니다(하루·시아·모아 20대, 작화선생 30대 후반 — 10대·20대 옷 장면에서는 23살 모습의 성인으로).

## 폴더
```
results/v6/img/      생성 결과 603장 (WebP)
results/v6/pose/     막대 인형 524장
results/v6/index.html  결과 모아 보기
data/cards.tsv       분석 카드 540장
data/groups.json     묶음·배역·대표
data/v6/             생성 기록, 관절점(poses.json), 실제로 돌린 작업 목록
refs/                참고 그림(얼굴·화풍·옷·앵글)
build/               카드→묶음→작업 목록 빌드, 막대 인형 추출, 실행 파일(run_all.bat)
docs/                기획안, 구성안, 표지·장면 GPT 요청(gpt_jobs.jsonl, gpt_refs/)
```

## 더 알고 싶다면 (rack03 앞 편)
포즈 [ai_series_03 7-8](https://adminmrobo.github.io/ai_series_03/7-8_pose_exam.html) ·
머리 [09 헤어 캐스팅](https://adminmrobo.github.io/drawing_lab_09/) · [헤어 라이브러리](https://adminmrobo.github.io/fruitfly-lab-expressions/hair.html) ·
카메라와 빛 [15 카메라 앵글](https://adminmrobo.github.io/drawing_lab_15/) ·
옷 [01 옷장](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [02 실천](https://adminmrobo.github.io/structure_first_drawing_lab_02/) ·
표정 [06 표정](https://adminmrobo.github.io/drawing_lab_06/) · [08 감정 세기](https://adminmrobo.github.io/drawing_lab_08/) · [17 감정 지도](https://adminmrobo.github.io/drawing_lab_17/) ·
노출 수위 [ai_series_03 7-7](https://adminmrobo.github.io/ai_series_03/7-7_lab_court.html) ·
화풍 [16 실사에 가까운 애니](https://adminmrobo.github.io/drawing_lab_16/)

---

<a id="en"></a>

# Prompt Design Lab 00 — Read one picture through seven angles, then redraw it with our crew

Pick a picture you like and break it into seven angles — **pose, hair, camera & light, clothing, expression, exposure level, art style** — then assemble a prompt from those values and redraw it with the lab crew (Haru, Sia, Moa, the Art Sensei). This hands-on practice takes place on the set of the "Prompt Studio" photo shoot, with the Doctor as director, AbaBot as camera director, the Fruit Fly as cinematographer, and staff X1–X3.

- By Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Location: ahnboat.xyz lab server rack03 · Character design · Floor 1 J Prompt Design
- Status: explanation page v1.0 released (2026-12-20) — https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.en.html

## Language

This series is available in the Korean original and six translations.

- To choose: use the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, it switches to that language version. Opening a translated address keeps it as is.
- Append something like `?lang=en` to the address to open it directly in that language.
- Language files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.vi.html) |
<!-- /i18n:langtable -->

## What you can see now
| What | Location |
|---|---|
| Generated results gallery (603 images, by group) | [`results/v6/`](results/v6/) |
| Content plan (characters · 9-part structure) | [`docs/CONTENT_PLAN.md`](docs/CONTENT_PLAN.md) |
| Planning doc (seven analysis-card items, decisions) | [`docs/PLAN.md`](docs/PLAN.md) |

## How it was made
1. **Analysis cards** — The 540 source images (1 of 541 excluded) were broken into seven angles plus background, props, and number of people (`data/cards.tsv`).
2. **Groups and roles** — Card values were used to sort them into 7 groups, with a role set for each (`build/groups.py`, `data/groups.json`).
   School look · bright · street → Haru; school look · calm · night · maid → Sia; café · flowers · magical girl → Moa; office · knight · witch → Art Sensei.
3. **Role of reference images** — For each picture, a face reference, a style and shot-size reference, a group outfit, an angle, and a stick figure (17 joint points) were chosen and attached (`refs/`, `results/v6/pose/`).
4. **Prompt assembly** — 603 lines were created with `build/make_jobs.py --all --groups`. For each group, 3 representative images (G7 has one each of maid, magical girl, and knight) are drawn by all four characters for comparison.
5. **Local generation** — Run on the owner's server (RTX 5060 Ti 16GB) with Qwen-Image-2.1 at 25 steps. About 110 seconds per image on average, roughly 23.8 hours in total (`data/v6/log_21.csv`).

## Image labeling rule
- **All locally generated images are labeled "Locally generated · Qwen-Image-2.1".** This distinguishes them from the cover and scene art (small pixel art made with GPT).
- Qwen-Image-2.1 is licensed for research and evaluation only (Qwen Research License), so the locally generated images in this repository are for non-commercial research use only.
- The original images (the analysis targets) are not included in the repository.
- All characters are adults (Haru, Sia, and Moa in their 20s; the Art Sensei in her late 30s — in the 10s/20s costume scenes, shown as adults in their 23-year-old appearance).

## Folder
```
results/v6/img/      생성 결과 603장 (WebP)
results/v6/pose/     막대 인형 524장
results/v6/index.html  결과 모아 보기
data/cards.tsv       분석 카드 540장
data/groups.json     묶음·배역·대표
data/v6/             생성 기록, 관절점(poses.json), 실제로 돌린 작업 목록
refs/                참고 그림(얼굴·화풍·옷·앵글)
build/               카드→묶음→작업 목록 빌드, 막대 인형 추출, 실행 파일(run_all.bat)
docs/                기획안, 구성안, 표지·장면 GPT 요청(gpt_jobs.jsonl, gpt_refs/)
```

## Want to learn more? (earlier episodes at rack03)
Pose [ai_series_03 7-8](https://adminmrobo.github.io/ai_series_03/7-8_pose_exam.html) ·
Hair [09 Hair Casting](https://adminmrobo.github.io/drawing_lab_09/) · [Hair Library](https://adminmrobo.github.io/fruitfly-lab-expressions/hair.html) ·
Camera & light [15 Camera Angles](https://adminmrobo.github.io/drawing_lab_15/) ·
Clothing [01 Wardrobe](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [02 Practice](https://adminmrobo.github.io/structure_first_drawing_lab_02/) ·
Expression [06 Expressions](https://adminmrobo.github.io/drawing_lab_06/) · [08 Emotion Intensity](https://adminmrobo.github.io/drawing_lab_08/) · [17 Emotion Map](https://adminmrobo.github.io/drawing_lab_17/) ·
Exposure level [ai_series_03 7-7](https://adminmrobo.github.io/ai_series_03/7-7_lab_court.html) ·
Art style [16 Realistic Anime](https://adminmrobo.github.io/drawing_lab_16/)

---

<a id="zh"></a>

# 提示词设计研究室 00 — 把一张图按七个维度拆开读，再用我们的角色重新绘制

选一张喜欢的图，按**姿势·发型·镜头与光线·服装·表情·暴露程度·画风**七个维度拆开记录，再用这些值组装提示词，用研究室成员（Haru、Sia、Moa、作画老师）重新绘制。舞台是「提示词工作室」写真拍摄现场，总导演博士、摄影指导算盘宝、摄影助理果蝇研究员和工作人员 X1~X3 共同参与。

- 作者：Ahn Sangsun（M-Robo 公司 CEO）· [作者简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- 位置：ahnboat.xyz 研究所服务器 rack03 角色设计 · 1 号馆 J 提示词设计
- 状态：讲解页 v1.0 公开（2026-12-20）— https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.zh.html

## 语言

本系列有韩语原版和 6 个外语版本。

- 选择方法：点击页面最上方菜单中的 🌐 语言选择框，或右下角 🌐 横幅。所选语言会记录在浏览器中。
- 自动切换：首次访问韩语页面时，若浏览器语言为支持的语言，将自动切换到该语言版。通过翻译版地址访问时则直接打开。
- 在地址末尾加上 `?lang=en` 等参数即可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.vi.html) |
<!-- /i18n:langtable -->

## 现在可以看到的内容
| 内容 | 位置 |
|---|---|
| 生成结果一览（603 张，按组） | [`results/v6/`](results/v6/) |
| 内容构成方案（角色·9 部分结构） | [`docs/CONTENT_PLAN.md`](docs/CONTENT_PLAN.md) |
| 企划方案（分析卡七项、决定事项） | [`docs/PLAN.md`](docs/PLAN.md) |

## 制作方法
1. **分析卡** — 将原图 540 张（541 张中排除 1 张）按七个维度，以及背景·道具·人数记录下来（`data/cards.tsv`）。
2. **分组与角色** — 按卡片值分为 7 组，并为每组确定角色（`build/groups.py`，`data/groups.json`）。
   校园风·明亮·街头 → Haru，校园风·沉稳·夜晚·女仆 → Sia，咖啡厅·花·魔法少女 → Moa，办公·骑士·魔女 → 作画老师。
3. **参考图的作用** — 逐张挑选并附上脸部、画风与景别、组内服装、视角，以及火柴人（17 个关节点）（`refs/`，`results/v6/pose/`）。
4. **提示词组装** — 用 `build/make_jobs.py --all --groups` 生成 603 行。每组的代表 3 张（G7 为女仆·魔法少女·骑士各 1 张）由四人全部绘制以便比较。
5. **本地生成** — 在您的服务器（RTX 5060 Ti 16GB）上用 Qwen-Image-2.1、25 步运行。单张平均约 110 秒，全部约 23.8 小时（`data/v6/log_21.csv`）。

## 图片标注原则
- **所有本地生成的图片都标注「本地生成 · Qwen-Image-2.1」。** 以便与封面·场景图（GPT 生成的小像素画）区分。
- Qwen-Image-2.1 采用研究·评估用途许可（Qwen Research License），因此本仓库中的本地生成图片仅供非商业研究使用。
- 原图（分析对象）不收录在仓库中。
- 所有角色均为成年人（Haru·Sia·Moa 为 20 多岁，作画老师为 30 岁后半 — 在 10 多岁、20 多岁服装场景中以 23 岁的成年人形象呈现）。

## 文件夹
```
results/v6/img/      생성 결과 603장 (WebP)
results/v6/pose/     막대 인형 524장
results/v6/index.html  결과 모아 보기
data/cards.tsv       분석 카드 540장
data/groups.json     묶음·배역·대표
data/v6/             생성 기록, 관절점(poses.json), 실제로 돌린 작업 목록
refs/                참고 그림(얼굴·화풍·옷·앵글)
build/               카드→묶음→작업 목록 빌드, 막대 인형 추출, 실행 파일(run_all.bat)
docs/                기획안, 구성안, 표지·장면 GPT 요청(gpt_jobs.jsonl, gpt_refs/)
```

## 想了解更多（rack03 前篇）
姿势 [ai_series_03 7-8](https://adminmrobo.github.io/ai_series_03/7-8_pose_exam.html) ·
发型 [09 发型搭配](https://adminmrobo.github.io/drawing_lab_09/) · [发型库](https://adminmrobo.github.io/fruitfly-lab-expressions/hair.html) ·
镜头与光线 [15 镜头角度](https://adminmrobo.github.io/drawing_lab_15/) ·
服装 [01 衣柜](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [02 实践](https://adminmrobo.github.io/structure_first_drawing_lab_02/) ·
表情 [06 表情](https://adminmrobo.github.io/drawing_lab_06/) · [08 情绪强度](https://adminmrobo.github.io/drawing_lab_08/) · [17 情绪地图](https://adminmrobo.github.io/drawing_lab_17/) ·
暴露程度 [ai_series_03 7-7](https://adminmrobo.github.io/ai_series_03/7-7_lab_court.html) ·
画风 [16 接近真人的动画风](https://adminmrobo.github.io/drawing_lab_16/)

---

<a id="ja"></a>

# プロンプト設計研究室 00 — 一枚の絵を七つの角度から読み、うちの仲間として描き直す

お気に入りの絵を一枚選び、**ポーズ・髪・カメラと光・服・表情・露出の度合い・画風**の七つに分けて書き出し、その値でプロンプトを組み立てて研究室の仲間（ハル・シア・モア・作画先生）として描き直す実践編です。「プロンプトスタジオ」の撮影現場を舞台に、総監督の博士、カメラ監督のアバボット、撮影監督のショウジョウバエ、スタッフのX1〜X3が参加します。

- 文 · 安尚善（(株)M-Robo 代表） · [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- 場所: ahnboat.xyz 研究所サーバー rack03 キャラクターデザイン · 1館 J プロンプト設計
- 状態: 解説ページ v1.0 公開（2026-12-20） — https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.ja.html

## 言語

このシリーズは韓国語の原本と外国語版6つで読めます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.vi.html) |
<!-- /i18n:langtable -->

## 今見られるもの
| 何 | 場所 |
|---|---|
| 生成結果の一覧（603枚、束ごと） | [`results/v6/`](results/v6/) |
| コンテンツ構成案（登場人物・9部構成） | [`docs/CONTENT_PLAN.md`](docs/CONTENT_PLAN.md) |
| 企画案（分析カード七項目、決定事項） | [`docs/PLAN.md`](docs/PLAN.md) |

## 作り方
1. **分析カード** — 原本540枚（541枚のうち1枚を除外）を、七つの角度と背景・小物・人数に分けて書き出しました（`data/cards.tsv`）。
2. **束と役割** — カードの値で7つの束に分け、束ごとに役割を決めました（`build/groups.py`, `data/groups.json`）。
   スクールルック・明るい・街 → ハル、スクールルック・落ち着き・夜・メイド → シア、カフェ・花・魔法少女 → モア、オフィス・騎士・魔女 → 作画先生。
3. **参考画の役割** — 顔、画風とショットの大きさ、束の服、アングル、棒人形（関節点17個）を、絵ごとに選んで貼りました（`refs/`, `results/v6/pose/`）。
4. **プロンプトの組み立て** — `build/make_jobs.py --all --groups` で603行を作りました。束ごとに代表3枚（G7はメイド・魔法少女・騎士を1枚ずつ）は四人全員で描いて比べます。
5. **ローカル生成** — 会員様のサーバー（RTX 5060 Ti 16GB）で Qwen-Image-2.1、25ステップで回しました。一枚あたり約110秒、全体で約23.8時間（`data/v6/log_21.csv`）。

## 絵の表記の原則
- **ローカルで作った絵には、すべて「ローカル生成 · Qwen-Image-2.1」のラベルを付けます。** 表紙・場面の絵（GPTで作った小さなピクセルアート）と区別するためです。
- Qwen-Image-2.1 は研究・評価目的のライセンス（Qwen Research License）なので、このリポジトリのローカル生成画は非商用の研究目的にのみ使います。
- 原本の絵（分析対象）はリポジトリに載せていません。
- 登場人物はすべて成人です（ハル・シア・モアは20代、作画先生は30代後半。10代・20代の服の場面では23歳の姿の成人として）。

## フォルダ
```
results/v6/img/      생성 결과 603장 (WebP)
results/v6/pose/     막대 인형 524장
results/v6/index.html  결과 모아 보기
data/cards.tsv       분석 카드 540장
data/groups.json     묶음·배역·대표
data/v6/             생성 기록, 관절점(poses.json), 실제로 돌린 작업 목록
refs/                참고 그림(얼굴·화풍·옷·앵글)
build/               카드→묶음→작업 목록 빌드, 막대 인형 추출, 실행 파일(run_all.bat)
docs/                기획안, 구성안, 표지·장면 GPT 요청(gpt_jobs.jsonl, gpt_refs/)
```

## さらに知りたい方へ（rack03 の前の回）
ポーズ [ai_series_03 7-8](https://adminmrobo.github.io/ai_series_03/7-8_pose_exam.html) ·
髪 [09 ヘアキャスティング](https://adminmrobo.github.io/drawing_lab_09/) · [ヘアライブラリ](https://adminmrobo.github.io/fruitfly-lab-expressions/hair.html) ·
カメラと光 [15 カメラアングル](https://adminmrobo.github.io/drawing_lab_15/) ·
服 [01 衣装棚](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [02 実践](https://adminmrobo.github.io/structure_first_drawing_lab_02/) ·
表情 [06 表情](https://adminmrobo.github.io/drawing_lab_06/) · [08 感情の強さ](https://adminmrobo.github.io/drawing_lab_08/) · [17 感情マップ](https://adminmrobo.github.io/drawing_lab_17/) ·
露出の度合い [ai_series_03 7-7](https://adminmrobo.github.io/ai_series_03/7-7_lab_court.html) ·
画風 [16 実写に近いアニメ](https://adminmrobo.github.io/drawing_lab_16/)

---

<a id="uz"></a>

# Prompt loyihalash laboratoriyasi 00 — bitta rasmni yetti qirrada o'qib, o'z jamoamiz bilan qayta chizish

Yoqqan bitta rasmni **poza·bosh·kamera va yorug'lik·kiyim·ifoda·ochiqlik darajasi·uslub** yetti qirraga bo'lib yozing, shu qiymatlar bilan promptni yig'ing va laboratoriya jamoasi (Haru, Sia, Moa, rassom ustoz) bilan qayta chizing. «Prompt studiyasi» foto-suratga olish maydonini sahna qilib, bosh direktor doktor, kamera direktori AbaBot, operator meva pashshasi va xodimlar X1–X3 birga ishtirok etadi.

- Muallif: Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Joyi: ahnboat.xyz tadqiqot markazi serveri rack03 Personaj dizayni · 1-xona J Prompt loyihalash
- Holati: tushuntirish sahifasi v1.0 e'lon qilindi (2026-12-20) — https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.uz.html

## Til

Bu seriyani koreys asl nusxasi va 6 ta tarjima tilida ko'rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash ro'yxatidan yoki pastki o'ng burchakdagi 🌐 belgidan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o'tish: koreyscha sahifaga birinchi marta kirilganda, brauzer tili qo'llab-quvvatlanadigan bo'lsa, o'sha tildagi sahifaga o'tiladi. Tarjima manzili bilan kirilsa, o'sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shilsa, o'sha tilda darhol ochiladi.
- Til fayllari `nom.tilkodi.html` ko'rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.vi.html) |
<!-- /i18n:langtable -->

## Hozir ko'rish mumkin bo'lganlar
| Nima | Joyi |
|---|---|
| Yaratish natijalari to'plami (603 ta, guruhlar bo'yicha) | [`results/v6/`](results/v6/) |
| Kontent tuzilmasi (qahramonlar·9 qism tuzilishi) | [`docs/CONTENT_PLAN.md`](docs/CONTENT_PLAN.md) |
| Reja (tahlil kartasining yetti bandi, qarorlar) | [`docs/PLAN.md`](docs/PLAN.md) |

## Qanday qilindi
1. **Tahlil kartasi** — asl 540 ta rasm (541 tadan 1 tasi chiqarilgan) yetti qirra, fon, buyum va odamlar soniga ko'ra yozib chiqildi (`data/cards.tsv`).
2. **Guruhlar va rollar** — karta qiymatlari bo'yicha 7 guruhga bo'lindi va har guruhga rol berildi (`build/groups.py`, `data/groups.json`).
   Maktab uslubi·yorqin·ko'cha → Haru, maktab uslubi·sokin·kecha·xizmatkor → Sia, kafe·gul·sehrgar qiz → Moa, ofis·ritsar·jodugar → rassom ustoz.
3. **Malumot rasmlarining vazifasi** — har bir rasm uchun yuz, uslub va kadr hajmi, guruh kiyimi, burchak va tayoq-odamcha (17 bo'g'im nuqtasi) tanlab qo'shildi (`refs/`, `results/v6/pose/`).
4. **Promptni yig'ish** — `build/make_jobs.py --all --groups` bilan 603 qator tuzildi. Har guruhdan 3 ta vakil rasm (G7 uchun xizmatkor·sehrgar qiz·ritsar dan 1 tadan) to'rtala qahramon bilan chizilib solishtiriladi.
5. **Mahalliy yaratish** — tadqiqot serveringizda (RTX 5060 Ti 16GB) Qwen-Image-2.1 bilan, 25 bosqichda ishlatildi. Bitta rasm o'rtacha ~110 soniya, jami taxminan 23,8 soat (`data/v6/log_21.csv`).

## Rasm belgilash tamoyili
- **Mahalliy yaratilgan barcha rasmlarda «Mahalliy yaratish · Qwen-Image-2.1» yorlig'i bor.** Bu muqova va sahna rasmlaridan (GPT bilan yaratilgan kichik piksel-art) farqlash uchun.
- Qwen-Image-2.1 tadqiqot va baholash uchun litsenziyalangan (Qwen Research License), shuning uchun bu omborda mahalliy yaratilgan rasmlar faqat tijoriy bo'lmagan tadqiqot uchun ishlatiladi.
- Asl rasmlar (tahlil obyekti) omborga joylanmagan.
- Barcha qahramonlar kattalar (Haru, Sia, Moa — 20 yosh, rassom ustoz — 30 yoshning oxiri; 10–20 yoshlik kiyim sahnalarida 23 yoshli kattalar qiyofasida).

## Papka
```
results/v6/img/      생성 결과 603장 (WebP)
results/v6/pose/     막대 인형 524장
results/v6/index.html  결과 모아 보기
data/cards.tsv       분석 카드 540장
data/groups.json     묶음·배역·대표
data/v6/             생성 기록, 관절점(poses.json), 실제로 돌린 작업 목록
refs/                참고 그림(얼굴·화풍·옷·앵글)
build/               카드→묶음→작업 목록 빌드, 막대 인형 추출, 실행 파일(run_all.bat)
docs/                기획안, 구성안, 표지·장면 GPT 요청(gpt_jobs.jsonl, gpt_refs/)
```

## Ko'proq bilmoqchi bo'lsangiz (rack03 oldingi qism)
Poza [ai_series_03 7-8](https://adminmrobo.github.io/ai_series_03/7-8_pose_exam.html) ·
Bosh [09 soch tanlash](https://adminmrobo.github.io/drawing_lab_09/) · [soch kutubxonasi](https://adminmrobo.github.io/fruitfly-lab-expressions/hair.html) ·
Kamera va yorug'lik [15 kamera burchaklari](https://adminmrobo.github.io/drawing_lab_15/) ·
Kiyim [01 javon](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [02 amaliyot](https://adminmrobo.github.io/structure_first_drawing_lab_02/) ·
Ifoda [06 ifoda](https://adminmrobo.github.io/drawing_lab_06/) · [08 his kuchi](https://adminmrobo.github.io/drawing_lab_08/) · [17 his xaritasi](https://adminmrobo.github.io/drawing_lab_17/) ·
Ochiqlik darajasi [ai_series_03 7-7](https://adminmrobo.github.io/ai_series_03/7-7_lab_court.html) ·
Uslub [16 haqiqatga yaqin anime](https://adminmrobo.github.io/drawing_lab_16/)

---

<a id="ru"></a>

# Лаборатория дизайна промптов 00 — прочитать одну картинку по семи осям и переснять её с нашими героями

Это практическая работа: выберите картинку, разложите её на **позу, причёску, камеру и свет, одежду, выражение, уровень откровенности и стиль рисовки**, соберите из этих значений промпт и перерисуйте её нашими героями (Хару, Сия, Моа, учитель-художник). Съёмочная площадка — фотостудия «Промпт-студии»: главный режиссёр Доктор, оператор АбаБот, съёмку ведёт Дрозофила, помощники X1–X3.

- Автор: Ан Сансун (генеральный директор M-Robo) · [Об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Расположение: ahnboat.xyz, сервер лаборатории rack03. Дизайн персонажей · Зал 1 J, дизайн промптов
- Статус: страница с разбором v1.0 опубликована (2026-12-20) — https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.ru.html

## Язык

Эта серия доступна на корейском оригинале и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом заходе на корейскую страницу, если язык браузера поддерживается, страница откроется в этом языке. Адреса переводов открываются как есть.
- Добавьте к адресу `?lang=en`, например, чтобы сразу открыть нужный язык.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.vi.html) |
<!-- /i18n:langtable -->

## Что можно посмотреть сейчас
| Что | Где |
|---|---|
| Галерея результатов генерации (603 изображения, по группам) | [`results/v6/`](results/v6/) |
| План содержания (персонажи, структура из 9 частей) | [`docs/CONTENT_PLAN.md`](docs/CONTENT_PLAN.md) |
| Проект (семь пунктов карточки анализа, принятые решения) | [`docs/PLAN.md`](docs/PLAN.md) |

## Как это сделано
1. **Карточки анализа** — 540 исходных картинок (одна из 541 исключена) разложены по семи осям, фону, реквизиту и числу людей (`data/cards.tsv`).
2. **Группы и роли** — по значениям карточек картинки разделены на 7 групп, для каждой группы назначена роль (`build/groups.py`, `data/groups.json`).
   Школьный стиль·светлое·улица → Хару, школьный стиль·спокойное·ночь·горничная → Сия, кафе·цветы·волшебница → Моа, офис·рыцарь·ведьма → учитель-художник.
3. **Роль референсов** — для каждой картинки подобраны лицо, стиль и размер плана, групповая одежда, ракурс и манекен-скелет (17 точек сустава) (`refs/`, `results/v6/pose/`).
4. **Сборка промптов** — командой `build/make_jobs.py --all --groups` создано 603 задания. В каждой группе три репрезентативные картинки (в G7 по одной: горничная, волшебница, рыцарь) рисуются всеми четырьмя персонажами для сравнения.
5. **Локальная генерация** — на вашем сервере (RTX 5060 Ti 16 ГБ) Qwen-Image-2.1, 25 шагов. Одна картинка ~110 секунд, всего около 23,8 часа (`data/v6/log_21.csv`).

## Правила подписей к изображениям
- **На всех картинках, созданных локально, стоит подпись «Локальная генерация · Qwen-Image-2.1».** Так они отличаются от обложек и сценических иллюстраций (пиксель-арт, созданный GPT).
- Qwen-Image-2.1 выпущен по исследовательской лицензии (Qwen Research License), поэтому локально созданные изображения этого репозитория разрешено использовать только в некоммерческих исследовательских целях.
- Исходные картинки (объект анализа) в репозиторий не включены.
- Все персонажи — взрослые (Хару, Сия, Моа — около 20 лет, учитель-художник — конец 30-х; в сценах с одеждой школьниц и студенток — взрослые в облике 23-летних).

## Папка
```
results/v6/img/      생성 결과 603장 (WebP)
results/v6/pose/     막대 인형 524장
results/v6/index.html  결과 모아 보기
data/cards.tsv       분석 카드 540장
data/groups.json     묶음·배역·대표
data/v6/             생성 기록, 관절점(poses.json), 실제로 돌린 작업 목록
refs/                참고 그림(얼굴·화풍·옷·앵글)
build/               카드→묶음→작업 목록 빌드, 막대 인형 추출, 실행 파일(run_all.bat)
docs/                기획안, 구성안, 표지·장면 GPT 요청(gpt_jobs.jsonl, gpt_refs/)
```

## Хотите узнать больше (статьи о rack03)
Поза [ai_series_03 7-8](https://adminmrobo.github.io/ai_series_03/7-8_pose_exam.html) ·
Причёска [09 Подбор причёсок](https://adminmrobo.github.io/drawing_lab_09/) · [Библиотека причёсок](https://adminmrobo.github.io/fruitfly-lab-expressions/hair.html) ·
Камера и свет [15 Ракурсы камеры](https://adminmrobo.github.io/drawing_lab_15/) ·
Одежда [01 Гардероб](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [02 Практика](https://adminmrobo.github.io/structure_first_drawing_lab_02/) ·
Выражение [06 Выражения](https://adminmrobo.github.io/drawing_lab_06/) · [08 Сила эмоции](https://adminmrobo.github.io/drawing_lab_08/) · [17 Карта эмоций](https://adminmrobo.github.io/drawing_lab_17/) ·
Уровень откровенности [ai_series_03 7-7](https://adminmrobo.github.io/ai_series_03/7-7_lab_court.html) ·
Стиль [16 Аниме, похожее на реализм](https://adminmrobo.github.io/drawing_lab_16/)

---

<a id="vi"></a>

# Phòng nghiên cứu thiết kế prompt 00 — đọc một bức tranh theo bảy hướng, rồi vẽ lại thành các thành viên trong nhà

Đây là bài thực hành: chọn một bức tranh ưng ý, chia thành **dáng đứng · kiểu tóc · máy quay và ánh sáng · trang phục · biểu cảm · mức độ lộ · phong cách vẽ** bảy hướng, ghi giá trị cho từng hướng, rồi ghép thành prompt để vẽ lại với các thành viên trong phòng (Haru·Sia·Moa·Thầy họa sĩ). Sân khấu là trường quay chụp ảnh "Studio Prompt", với Tiến sĩ đạo diễn tổng, AbaBot làm đạo diễn máy quay, Ruồi giấm làm quay phim và X1~X3 làm ê-kíp.

- Bài viết · Ahn Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Vị trí: máy chủ phòng nghiên cứu ahnboat.xyz rack03 · Thiết kế nhân vật · Tầng 1 J thiết kế prompt
- Trạng thái: trang giải thích v1.0 đã công bố (2026-12-20) — https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.vi.html

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_prompt_design_00/index.vi.html) |
<!-- /i18n:langtable -->

## Những gì xem được bây giờ
| Nội dung | Vị trí |
|---|---|
| Tổng hợp kết quả tạo ảnh (603 ảnh, theo nhóm) | [`results/v6/`](results/v6/) |
| Dàn ý nội dung (nhân vật · cấu trúc 9 phần) | [`docs/CONTENT_PLAN.md`](docs/CONTENT_PLAN.md) |
| Đề xuất (bảy mục thẻ phân tích, các quyết định) | [`docs/PLAN.md`](docs/PLAN.md) |

## Cách làm
1. **Thẻ phân tích** — chia 540 ảnh gốc (bỏ 1 trong 541 ảnh) thành bảy hướng cùng nền, đạo cụ và số người (`data/cards.tsv`).
2. **Nhóm và vai diễn** — dựa trên giá trị thẻ chia thành 7 nhóm, mỗi nhóm có vai diễn riêng (`build/groups.py`, `data/groups.json`).
   Đồng phục·tươi sáng·đường phố → Haru, đồng phục·điềm đạm·đêm·hầu gái → Sia, quán cà phê·hoa·phép thuật → Moa, văn phòng·hiệp sĩ·phù thủy → Thầy họa sĩ.
3. **Vai trò ảnh tham chiếu** — với mỗi ảnh chọn và đính kèm khuôn mặt, phong cách và cỡ khung hình, trang phục theo nhóm, góc máy, và hình que người (17 điểm khớp) (`refs/`, `results/v6/pose/`).
4. **Ghép prompt** — chạy `build/make_jobs.py --all --groups` để tạo 603 dòng. Mỗi nhóm có 3 ảnh đại diện (G7 mỗi kiểu hầu gái·phép thuật·hiệp sĩ 1 ảnh) được vẽ cả bốn người để so sánh.
5. **Tạo cục bộ** — trên máy chủ của bạn (RTX 5060 Ti 16GB) dùng Qwen-Image-2.1, 25 bước. Trung bình khoảng 110 giây mỗi ảnh, tổng khoảng 23.8 giờ (`data/v6/log_21.csv`).

## Nguyên tắc ghi nhãn ảnh
- **Mọi ảnh tạo cục bộ đều gắn nhãn 「Tạo cục bộ · Qwen-Image-2.1」.** Để phân biệt với ảnh bìa và ảnh cảnh (pixel art nhỏ tạo bằng GPT).
- Qwen-Image-2.1 theo giấy phép nghiên cứu·đánh giá (Qwen Research License), nên ảnh tạo cục bộ trong kho này chỉ dùng cho nghiên cứu phi thương mại.
- Ảnh gốc (đối tượng phân tích) không được đưa lên kho.
- Mọi nhân vật đều là người trưởng thành (Haru·Sia·Moa ở độ tuổi 20, Thầy họa sĩ cuối 30 — ở cảnh trang phục tuổi 10–20 thì là người lớn dáng 23 tuổi).

## Thư mục
```
results/v6/img/      생성 결과 603장 (WebP)
results/v6/pose/     막대 인형 524장
results/v6/index.html  결과 모아 보기
data/cards.tsv       분석 카드 540장
data/groups.json     묶음·배역·대표
data/v6/             생성 기록, 관절점(poses.json), 실제로 돌린 작업 목록
refs/                참고 그림(얼굴·화풍·옷·앵글)
build/               카드→묶음→작업 목록 빌드, 막대 인형 추출, 실행 파일(run_all.bat)
docs/                기획안, 구성안, 표지·장면 GPT 요청(gpt_jobs.jsonl, gpt_refs/)
```

## Muốn tìm hiểu thêm (bài trước của rack03)
Dáng đứng [ai_series_03 7-8](https://adminmrobo.github.io/ai_series_03/7-8_pose_exam.html) ·
Kiểu tóc [09 Chọn tóc](https://adminmrobo.github.io/drawing_lab_09/) · [Thư viện tóc](https://adminmrobo.github.io/fruitfly-lab-expressions/hair.html) ·
Máy quay và ánh sáng [15 Góc máy](https://adminmrobo.github.io/drawing_lab_15/) ·
Trang phục [01 Tủ đồ](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [02 Thực hành](https://adminmrobo.github.io/structure_first_drawing_lab_02/) ·
Biểu cảm [06 Biểu cảm](https://adminmrobo.github.io/drawing_lab_06/) · [08 Cường độ cảm xúc](https://adminmrobo.github.io/drawing_lab_08/) · [17 Bản đồ cảm xúc](https://adminmrobo.github.io/drawing_lab_17/) ·
Mức độ lộ [ai_series_03 7-7](https://adminmrobo.github.io/ai_series_03/7-7_lab_court.html) ·
Phong cách [16 Anime gần thực tế](https://adminmrobo.github.io/drawing_lab_16/)
