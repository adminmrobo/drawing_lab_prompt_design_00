# 프롬프트 설계 연구실 00 — 그림 한 장을 일곱 갈래로 읽고, 우리 식구로 다시 찍기

마음에 드는 그림 한 장을 **포즈·머리·카메라와 빛·옷·표정·노출 수위·화풍** 일곱 갈래로 나눠 적고, 그 값으로 프롬프트를 조립해 연구실 식구(하루·시아·모아·작화선생)로 다시 그리는 실전 연습 편입니다. 「프롬프트 스튜디오」 화보 촬영장을 무대로, 총감독 박사·카메라 감독 주판봇·촬영감독 초파리·스태프 X1~X3가 함께합니다.

- 글 · 안상선 ((주)M-Robo 대표) · [저자 소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- 위치: ahnboat.xyz 연구소 서버 rack03 캐릭터 디자인 · 1관 J 프롬프트 설계
- 상태: 해설 페이지 v1.0 공개(2026-12-20) — https://adminmrobo.github.io/drawing_lab_prompt_design_00/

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
