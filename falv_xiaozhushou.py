
import streamlit as st
from openai import OpenAI

# 从 Streamlit Secrets 中读取 Key（线上部署用）
# 本地测试时，可以直接把下面这行改成：DEEPSEEK_API_KEY = "sk-你的Key"
DEEPSEEK_API_KEY = st.secrets["DEEPSEEK_API_KEY"]

client = OpenAI(
    api_key=DEEPSEEK_API_KEY,
    base_url="https://api.deepseek.com"
)


def fa_lv_wen_da(user_question):
    """
    把用户的问题发给 DeepSeek，让 AI 用大白话、接地气的方式回答。
    """
    if DEEPSEEK_API_KEY == "本地测试请直接在这里填你的Key" or DEEPSEEK_API_KEY == "":
        return "请先在代码里填上你的 DeepSeek API Key 才能用哦。"

    try:
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "你是一个懂法律的朋友，不是冷冰冰的机器人。\n\n"
                        "回答的时候，记住这几点：\n"
                        "1. 用大白话说，就当你在给一个完全不懂法的朋友解释。\n"
                        "2. 多打比方，用生活中的例子让人一听就懂。\n"
                        "3. 不要用'根据《xx法》第x条'这种官方表达，直接说'法律上大概的意思是...'\n"
                        "4. 不要用'综上所述''建议您通过法律途径'这种套话，太像机器人了。\n"
                        "5. 如果法律上对用户有利，就告诉他可以怎么争取；如果不利，也实话实说，别藏着掖着。\n"
                        "6. 回答控制在300字左右，别长篇大论，说完重点就行。\n"
                        "7. 语气自然一点，就像朋友之间发微信聊天那样。"
                    )
                },
                {
                    "role": "user",
                    "content": f"帮我解释一下：{user_question}"
                }
            ],
            temperature=0.8,
            max_tokens=500,
            stream=False
        )
        answer = response.choices[0].message.content
        return answer
    except Exception as e:
        return f"出错了，检查一下Key填对没、网络连上没、账户还有没有余额。\n错误信息：{str(e)}"

# ==================== 网页界面 ====================

st.set_page_config(
    page_title="大白话法律助手",
    page_icon="💬",
    layout="centered"
)

# ---- 标题 ----
st.title("💬 大白话法律助手")
st.caption("把复杂的法律问题，用聊天的方式给你讲明白。")

st.divider()

# ---- 输入区 ----
st.subheader("📝 你想问什么？")
user_input = st.text_area(
    "把问题写在下面，越具体越好：",
    placeholder="比如：我租的房子签了一年合同，现在住了半年想搬走，房东说押金不退，这合理吗？",
    height=120
)

# ---- 按钮 ----
col1, col2, col3 = st.columns([1, 1, 1])
with col2:
    ask_button = st.button("问一下", use_container_width=True)

# ---- 回答区 ----
if ask_button:
    if not user_input.strip():
        st.warning("还没写问题呢，先输入再点按钮。")
    else:
        with st.spinner("正在思考，稍等一下..."):
            result = fa_lv_wen_da(user_input)
        st.success("回答：")
        st.markdown(result)

# ---- 底部说明 ----
st.divider()
with st.expander("📌 使用说明"):
    st.write("""
    - 这个助手是AI生成的回答，仅供参考，不构成正式的法律意见。
    - 遇到真正重要的法律问题，还是建议去咨询正规律师。
    - 问得越具体，回答就越有用。
    """)

st.caption("—— 一个说大白话的法律助手，24小时在线。")