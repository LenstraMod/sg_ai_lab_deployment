import streamlit as st

def Home():
    st.title("Hello World")
    st.header("1.Text")
    st.subheader("This is subheader")
    st.write("Halo, hI")
    st.markdown("Aku itu **tebal** and *italic*")

    st.header("3.Input")
    name = st.text_input("Nama Anda")
    color = st.selectbox("Warna Favorit", ["Merah","Biru","Hijau"])
    agree = st.checkbox("Aku setuju")

    if st.button("Submit"):
        st.success(f"Hi {name}, you chose {color}")
        st.write("Agree", agree)

    st.header("4.Layouts")
    left,right = st.columns(2)
    left.write("Left Column")
    rate = left.slider("Seberapa Keren Aku", min_value=0,max_value=5,value=3)

    right.write("Right Column")

def SlidePage():
    st.header("2.Slider")
    age = st.slider("Umurmu: ",min_value=0, max_value=100,value=20)
    st.write("Umur anda",age)

st.sidebar.title("My AI Kisah")
st.sidebar.write("Ini adalah AI gwe")

home_page = st.Page(Home, title="Home", icon="🏠", default=True)
slider_page = st.Page(SlidePage, title="Slider", icon="🛝")

page = st.navigation([home_page,slider_page],position="hidden")
st.sidebar.page_link(home_page)
st.sidebar.page_link(slider_page)

page.run()