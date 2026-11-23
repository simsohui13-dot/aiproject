import streamlit as st

# 페이지 기본 설정
st.set_page_config(
    page_title="나만의 디저트 추천기",
    page_icon="🍰",
    layout="centered"
)

# 디저트 데이터베이스 (이름, 필수/주요 재료, 특징, 유래, 난이도)
DESSERTS = [
    {
        "name": "티라미수 (Tiramisu)",
        "ingredients": ["크림치즈", "계란", "설탕", "커피", "코코아파우더", "생크림", "비스킷"],
        "features": "부드러운 마스카포네 크림치즈와 에스프레소에 적신 사보이아르디(레이디핑거) 비스킷, 쌉싸름한 코코아 파우더가 어우러진 이탈리아 대표 디저트입니다. 오븐 없이 차갑게 굳혀 만드는 것이 특징입니다.",
        "origin": "1960년대 후반 이탈리아 베네토주 트레비소(Treviso)의 레스토랑 '레 베케리에(Le Beccherie)'에서 탄생했습니다. 이탈리아어로 '나를 끌어올리다(기운 나게 하다)'라는 뜻(Tirami su)을 가지고 있습니다.",
        "difficulty": "쉬움 (노오븐)"
    },
    {
        "name": "크렘 브륄레 (Crème Brûlée)",
        "ingredients": ["생크림", "계란", "설탕", "바닐라빈"],
        "features": "차갑고 부드러운 커스터드 크림 위에 얇고 바삭하게 구운 캐러멜 설탕 막이 얹혀 있습니다. 숟가락으로 설탕 막을 톡 깨뜨려 크림과 함께 먹는 식감의 대비가 매력적입니다.",
        "origin": "1691년 프랑스의 요리사 프랑수아 마시알로(François Massialot)의 요리책에 처음 등장했습니다. 프랑스어로 '태운 크림'이라는 뜻이며, 영국 케임브리지 대학의 '트리니티 크림'에서 유래했다는 설도 있습니다.",
        "difficulty": "보통"
    },
    {
        "name": "브라우니 (Chocolate Brownie)",
        "ingredients": ["다크초콜릿", "버터", "설탕", "계란", "밀가루", "코코아파우더", "견과류"],
        "features": "겉은 얇고 바삭하며 속은 꾸덕꾸덕하고 진한 초콜릿 풍미가 가득한 구움과자입니다. 팽창제(베이킹파우더)를 거의 넣지 않아 케이크보다 밀도가 높고 묵직합니다.",
        "origin": "1893년 미국 시카고 만국박람회 당시, 팔머 하우스 호텔(Palmer House Hotel)의 주방장이 여성 방문객들이 도시락으로 간편하게 먹을 수 있는 초콜릿 디저트를 만들어 달라는 요청을 받고 개발했습니다.",
        "difficulty": "쉬움"
    },
    {
        "name": "프렌치 토스트 (French Toast)",
        "ingredients": ["식빵", "계란", "우유", "버터", "설탕", "시나몬"],
        "features": "달걀과 우유를 섞은 달콤한 반죽에 빵을 푹 적신 뒤 버터를 두른 팬에 노릇하게 구워낸 디저트입니다. 겉은 바삭하고 속은 푸딩처럼 촉촉합니다.",
        "origin": "고대 로마 시대의 요리책 《아피키우스(Apicius)》에도 기록되어 있을 만큼 역사가 깊습니다. 유럽 전역에서 딱딱하게 굳은 오래된 빵을 버리지 않고 맛있게 재활용하기 위해 탄생했습니다.",
        "difficulty": "매우 쉬움"
    },
    {
        "name": "판나코타 (Panna Cotta)",
        "ingredients": ["생크림", "우유", "설탕", "젤라틴", "바닐라빈", "딸기"],
        "features": "푸딩과 비슷하지만 계란 대신 젤라틴을 사용해 훨씬 탱글탱글하고 깔끔하며 진한 우유 풍미가 느껴지는 디저트입니다. 주로 베리류 콤포트나 캐러멜 소스를 곁들입니다.",
        "origin": "이탈리아 북부 피에몬테(Piemonte) 지방에서 유래했습니다. 이탈리아어로 '익힌 크림(Cooked Cream)'이라는 뜻으로, 과거 유제품이 풍부했던 지역에서 크림을 오래 보관하고 맛있게 먹기 위해 시작되었습니다.",
        "difficulty": "매우 쉬움 (노오븐)"
    },
    {
        "name": "마들렌 (Madeleine)",
        "ingredients": ["밀가루", "버터", "설탕", "계란", "레몬", "베이킹파우더"],
        "features": "조개껍데기 모양의 작고 폭신한 프랑스 전통 구움과자입니다. 레몬 제스트나 바닐라 향이 은은하게 나며, 반죽을 휴지시켜 구웠을 때 볼록하게 솟아오르는 '배꼽'이 품질의 기준이 됩니다.",
        "origin": "18세기 프랑스 로렌 지방의 코메르시(Commercy)에서 유래했습니다. 당시 로렌 공작의 연회에서 디저트가 부족해지자, '마들렌 폴미에'라는 하녀가 할머니의 레시피로 구워낸 과자가 큰 찬사를 받으며 그녀의 이름이 붙었습니다.",
        "difficulty": "보통"
    },
    {
        "name": "바나나 푸딩 (Banana Pudding)",
        "ingredients": ["바나나", "생크림", "우유", "계란", "설탕", "비스킷", "바닐라빈"],
        "features": "부드러운 바닐라 커스터드 크림, 달콤하게 숙성된 바나나, 그리고 크림의 수분을 머금어 케이크처럼 촉촉해진 계란과자(웨이퍼)가 층층이 쌓인 디저트입니다.",
        "origin": "19세기 후반 미국 남부 지역에서 시작되었습니다. 당시 미국에 바나나가 본격적으로 수입되기 시작하면서, 영국의 전통 디저트인 '트라이플(Trifle)'을 미국 남부식으로 변형해 만든 것이 시초입니다.",
        "difficulty": "쉬움 (노오븐)"
    },
    {
        "name": "스콘 (Scone)",
        "ingredients": ["밀가루", "버터", "우유", "설탕", "베이킹파우더", "계란"],
        "features": "겉은 바삭하고 속은 포슬포슬하며 담백한 맛이 특징입니다. 단맛이 강하지 않아 클로티드 크림이나 딸기잼을 듬뿍 얹어 홍차와 함께 즐깁니다.",
        "origin": "16세기 초 스코틀랜드에서 귀리 가루를 반죽해 번철에 구워 먹던 납작한 빵에서 유래했습니다. 이후 영국 빅토리아 시대에 애프터눈 티 문화가 정착하면서 오늘날의 오븐에 굽는 형태로 발전했습니다.",
        "difficulty": "쉬움"
    },
    {
        "name": "초코칩 쿠키 (Chocolate Chip Cookie)",
        "ingredients": ["밀가루", "버터", "설탕", "계란", "다크초콜릿", "베이킹파우더", "바닐라빈"],
        "features": "고소한 버터 반죽 속에 달콤한 초콜릿 청크가 박혀 있어 씹는 재미가 뛰어납니다. 굽는 시간에 따라 바삭한 식감부터 쫀득한 아메리칸 스타일의 식감까지 다양하게 즐길 수 있습니다.",
        "origin": "1938년 미국 매사추세츠주 '톨 하우스 인(Toll House Inn)' 여관을 운영하던 루스 웨이크필드(Ruth Wakefield)가 초콜릿 쿠키를 만들려다 코코아 파우더가 떨어져 초콜릿 바를 잘게 부숴 넣은 우연에서 탄생했습니다.",
        "difficulty": "매우 쉬움"
    },
    {
        "name": "딸기 쇼트케이크 (Strawberry Shortcake)",
        "ingredients": ["밀가루", "계란", "설탕", "생크림", "딸기", "우유", "버터"],
        "features": "폭신하고 가벼운 제누아즈(스펀지케이크) 시트 사이에 부드러운 동물성 생크림과 상큼한 생딸기를 층층이 샌드한 케이크로, 한국과 일본에서 특히 사랑받는 디저트입니다.",
        "origin": "원래 영국과 미국의 '쇼트케이크'는 비스킷에 가까운 바삭한 빵에 과일과 크림을 얹는 형태였으나, 1922년 일본의 제과점 '후지야(Fujiya)' 창업자가 일본인 입맛에 맞게 부드러운 스펀지케이크로 개량하면서 현재의 모습이 되었습니다.",
        "difficulty": "어려움"
    }
]

# 앱 타이틀 및 설명
st.title("🍰 냉장고 파먹기! 나만의 디저트 추천기")
st.markdown("현재 가지고 있는 재료를 선택하면, 만들 수 있는 **최적의 디저트**와 그 **특징 및 흥미로운 유래**를 알려드립니다.")
st.divider()

# 모든 고유 재료 추출 및 정렬
all_ingredients = sorted(list({ing for d in DESSERTS for ing in d["ingredients"]}))

# 사용자 입력 UI (멀티셀렉트)
selected_ingredients = st.multiselect(
    "🔍 보유하고 있는 재료를 모두 선택해주세요:",
    options=all_ingredients,
    placeholder="예: 계란, 설탕, 우유, 버터..."
)

# 추천 로직 실행
if st.button("디저트 추천받기 ✨", type="primary", use_container_width=True):
    if not selected_ingredients:
        st.warning("재료를 최소 1개 이상 선택해주세요!")
    else:
        selected_set = set(selected_ingredients)
        recommendations = []

        for dessert in DESSERTS:
            req_set = set(dessert["ingredients"])
            matched = selected_set.intersection(req_set)
            missing = req_set - selected_set

            # 선택한 재료가 1개라도 포함된 경우 후보에 추가
            if len(matched) > 0:
                match_rate = len(matched) / len(req_set) * 100
                recommendations.append({
                    "dessert": dessert,
                    "matched": sorted(list(matched)),
                    "missing": sorted(list(missing)),
                    "match_rate": match_rate,
                    "match_count": len(matched)
                })

        # 일치율(높은 순) -> 일치 개수(많은 순) 기준으로 정렬
        recommendations.sort(key=lambda x: (x["match_rate"], x["match_count"]), reverse=True)

        if not recommendations:
            st.info("선택하신 재료와 일치하는 디저트를 찾지 못했습니다. 다른 재료를 추가해보세요!")
        else:
            st.subheader(f"🎉 총 {len(recommendations)}개의 추천 디저트를 찾았어요!")

            for idx, rec in enumerate(recommendations):
                d = rec["dessert"]
                rate = rec["match_rate"]

                # 일치율에 따른 배지 표시
                if rate == 100:
                    badge = "🌟 바로 제작 가능 (재료 100% 일치)"
                elif rate >= 60:
                    badge = f"👍 추천 (재료 {rate:.0f}% 일치)"
                else:
                    badge = f"🛒 재료 추가 필요 (재료 {rate:.0f}% 일치)"

                with st.container(border=True):
                    col1, col2 = st.columns([3, 1])
                    with col1:
                        st.markdown(f"### {idx + 1}. {d['name']}")
                    with col2:
                        st.caption(f"난이도: **{d['difficulty']}**")

                    st.info(badge)

                    # 재료 보유 현황
                    st.markdown(f"✅ **보유한 재료 ({len(rec['matched'])}개):** {', '.join(rec['matched'])}")
                    if rec["missing"]:
                        st.markdown(f"❓ **더 필요한 재료 ({len(rec['missing'])}개):** :red[{', '.join(rec['missing'])}]")

                    st.markdown("---")
                    # 특징 및 유래 설명
                    st.markdown(f"**✨ 디저트의 특징**\n\n{d['features']}")
                    st.markdown(f"**📜 디저트의 유래**\n\n{d['origin']}")

# [추가] 연핑크색 배경 및 카드 스타일링
st.markdown(
    """
    <style>
    .stApp {
        background-color: #FFF0F5;
    }
    header[data-testid="stHeader"] {
        background-color: rgba(255, 240, 245, 0.8);
    }
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFFFF;
        border-radius: 15px;
        border: 1px solid #FFD1DC;
        box-shadow: 0 4px 10px rgba(255, 182, 193, 0.25);
        padding: 10px;
    }
    div.stButton > button:first-child {
        background-color: #FF85A1;
        color: white;
        border: none;
        border-radius: 10px;
        font-weight: bold;
    }
    div.stButton > button:first-child:hover {
        background-color: #FF6B8B;
        color: white;
    }
    </style>
    """,
    unsafe_allow_html=True
)

DESSERT_IMAGES = {
    "티라미수 (Tiramisu)": "https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?auto=format&fit=crop&w=800&q=80",
    "크렘 브륄레 (Crème Brûlée)": "https://images.unsplash.com/photo-1470124182917-cc6e71b22ecc?auto=format&fit=crop&w=800&q=80",
    "브라우니 (Chocolate Brownie)": "https://images.unsplash.com/photo-1606313564200-e75d5e30476c?auto=format&fit=crop&w=800&q=80",
    "프렌치 토스트 (French Toast)": "https://images.unsplash.com/photo-1484723091739-30a097e8f929?auto=format&fit=crop&w=800&q=80",
    "판나코타 (Panna Cotta)": "https://images.unsplash.com/photo-1488477181946-6428a0291777?auto=format&fit=crop&w=800&q=80",
    "마들렌 (Madeleine)": "https://images.unsplash.com/photo-1618426703623-c1b335803e07?auto=format&fit=crop&w=800&q=80",
    "바나나 푸딩 (Banana Pudding)": "https://images.unsplash.com/photo-1586040140378-b5634cb4c8fc?auto=format&fit=crop&w=800&q=80",
    "스콘 (Scone)": "https://images.unsplash.com/photo-1589119908995-c6837fa14848?auto=format&fit=crop&w=800&q=80",
    "초코칩 쿠키 (Chocolate Chip Cookie)": "https://images.unsplash.com/photo-1499636136210-6f4ee915583e?auto=format&fit=crop&w=800&q=80",
    "딸기 쇼트케이크 (Strawberry Shortcake)": "https://images.unsplash.com/photo-1565958011703-44f9829ba187?auto=format&fit=crop&w=800&q=80"
}
