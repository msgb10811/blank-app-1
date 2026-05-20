import streamlit as st

# 메뉴와 가격 데이터 (원본 유지)
menu = ['1.아메리카노', '2.카페라떼', '3.바닐라라떼', '4.딸기라떼']
price = [4000, 5000, 5500, 6000]

# 웹 앱 타이틀 및 헤더
st.title('☕ msgb cafe')
st.markdown('---')

# 1. 메뉴 선택 (원본의 number 입력 방식을 드롭다운 메뉴로 깔끔하게 대체)
# 만약 꼭 번호 숫자를 직접 입력하게 하고 싶다면 st.number_input을 사용해도 됩니다.
selected_menu = st.selectbox('메뉴를 선택해 주세요:', menu)

# 선택된 메뉴의 인덱스 가져오기 (0, 1, 2, 3)
menu_index = menu.index(selected_menu)

# 2. 수량 입력 (최소 1개, 기본값 1개)
count = st.number_input('수량을 입력하세요:', min_value=1, value=1, step=1)

st.markdown('---')

# 3. 주문 처리 및 결과 출력 (원본 조건문 로직 유지)
# 변환된 menu_index는 0부터 시작하므로 기존의 number==1 조건은 menu_index==0과 같습니다.
if menu_index == 0:
    total_price = count * price[0]
    st.success(f'선택하신 메뉴는 **{menu[0]}**입니다. 결제 금액은 **{total_price:,}원**입니다.')
elif menu_index == 1:
    total_price = count * price[1]
    st.success(f'선택하신 메뉴는 **{menu[1]}**입니다. 결제 금액은 **{total_price:,}원**입니다.')
elif menu_index == 2:
    total_price = count * price[2]
    st.success(f'선택하신 메뉴는 **{menu[2]}**입니다. 결제 금액은 **{total_price:,}원**입니다.')
elif menu_index == 3:
    total_price = count * price[3]
    st.success(f'선택하신 메뉴는 **{menu[3]}**입니다. 결제 금액은 **{total_price:,}원**입니다.')
else:
    st.error('메뉴를 다시 입력해 주세요.')

st.markdown('---')
st.info('👋 김주아의 카페를 이용해주셔서 감사합니다!')