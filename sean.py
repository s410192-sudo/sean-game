import random
import streamlit as st


def init_game():
    st.session_state.secret = random.randint(1, 100)
    st.session_state.low = 1
    st.session_state.high = 100
    st.session_state.msg = "請輸入 1 到 100 的整數"
    st.session_state.game_over = False
    st.session_state.count = 0


if "secret" not in st.session_state or "count" not in st.session_state:
    init_game()

st.title(" 終極密碼(只能猜7次！！)")
st.write(f"目前範圍：**{st.session_state.low} ~ {st.session_state.high}**")
st.write(st.session_state.msg)
st.write(f"還剩下**{7 - st.session_state.count}**次！")
st.write(f"現在猜了**{st.session_state.count}**次")

with st.form("guess_form", clear_on_submit=True):  # ← 改動 1：送出後重設表單
    guess = st.number_input(
        "輸入數字",
        min_value=1,
        max_value=100,
        value=None,  # ← 改動 2：預設值改為空白
        step=1,
        placeholder="輸入數字",  # 選配：空白框內的淡淡提示字
    )
    submitted = st.form_submit_button("送出", disabled=st.session_state.game_over)

if submitted:
    if guess is None:  # ← 改動 3：先擋掉空值，不扣次數
        st.session_state.msg = "⚠️ 請先輸入一個數字再送出"
    elif guess < st.session_state.low or guess > st.session_state.high:  # ← 記得改成 elif
        st.session_state.msg = f"⚠️ 請輸入 {st.session_state.low} ~ {st.session_state.high} 之間的數字"
    elif guess == st.session_state.secret:
        st.session_state.count += 1
        st.session_state.msg = f"💥 猜中了！密碼就是 {st.session_state.secret}（總共猜了 {st.session_state.count} 次）"
        st.session_state.game_over = True
    else:
        st.session_state.count += 1
        if guess < st.session_state.secret:
            st.session_state.low = guess + 1
            st.session_state.msg = "答案比你猜的大"
        else:
            st.session_state.high = guess - 1
            st.session_state.msg = "答案比你猜的小"

        if st.session_state.count >= 7:
            st.session_state.msg = f"猜太多次了遊戲結束！！密碼是 {st.session_state.secret} ：（"
            st.session_state.game_over = True
    st.rerun()

if st.button("重新開始"):
    init_game()
    st.rerun()
