
import streamlit as st
import random
import colorsys
import json

st.set_page_config(
    page_title="ColorCraft Studio",
    page_icon="🎨",
    layout="wide"
)

# ---------- THEME ----------
st.markdown("""
<style>
.stApp {
    background: #0b0b12;
    color: #f5f5f5;
}
[data-testid="stSidebar"] {
    background: #151520;
}
h1, h2, h3 {
    color: #ffffff;
}
div.stButton > button {
    background: #a855f7;
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
}
div.stButton > button:hover {
    background: #c084fc;
    color: white;
}
.palette-card {
    background: #171725;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #29293a;
}
</style>
""", unsafe_allow_html=True)

# ---------- STATE ----------
if "palette" not in st.session_state:
    st.session_state.palette = [
        "#7C3AED", "#A78BFA", "#C4B5FD",
        "#F0ABFC", "#F472B6"
    ]

if "favorites" not in st.session_state:
    st.session_state.favorites = []

if "gradient" not in st.session_state:
    st.session_state.gradient = None

# ---------- FUNCTIONS ----------
def random_color():
    return "#{:06X}".format(random.randint(0, 0xFFFFFF))

def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip("#")
    return tuple(
        int(hex_color[i:i+2], 16)
        for i in (0, 2, 4)
    )

def hex_to_hsl(hex_color):
    r, g, b = [v / 255 for v in hex_to_rgb(hex_color)]
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    return (
        round(h * 360),
        round(s * 100),
        round(l * 100)
    )

def generate_palette():
    return [random_color() for _ in range(5)]

# ---------- HEADER ----------
st.title("🎨 ColorCraft")
st.caption("Discover colors. Create combinations. Design beautifully.")

# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown("## ✨ ColorCraft Studio")
    page = st.radio(
        "Explore",
        [
            "Palette Generator",
            "Color Explorer",
            "Gradient Studio",
            "My Favorites"
        ]
    )
    st.markdown("---")
    st.caption("Your creative color workspace.")

# ---------- PALETTE GENERATOR ----------
if page == "Palette Generator":

    st.markdown("## 🌈 Palette Generator")
    st.write("Discover beautiful color combinations with one click.")

    if st.button("🎲 Generate New Palette", use_container_width=True):
        st.session_state.palette = generate_palette()

    palette = st.session_state.palette

    cols = st.columns(5)

    for i, color in enumerate(palette):
        with cols[i]:
            st.markdown(
                f"""
                <div style="
                    background:{color};
                    height:190px;
                    border-radius:13px;
                    border:1px solid #ffffff30;
                "></div>
                """,
                unsafe_allow_html=True
            )
            st.markdown(f"**{color}**")
            st.caption(f"RGB {hex_to_rgb(color)}")
            if st.button("📋 Copy", key=f"copy_{i}"):
                st.code(color)

    st.markdown("---")

    if st.button("❤️ Save This Palette"):
        if palette not in st.session_state.favorites:
            st.session_state.favorites.append(palette.copy())
            st.success("Palette saved to favorites!")
        else:
            st.info("This palette is already saved.")

    st.download_button(
        "⬇️ Download Palette JSON",
        json.dumps(palette, indent=4),
        file_name="colorcraft_palette.json",
        mime="application/json"
    )

# ---------- COLOR EXPLORER ----------
elif page == "Color Explorer":

    st.markdown("## 🔍 Color Explorer")
    st.write("Explore any color and discover its values.")

    color = st.color_picker(
        "Choose your color",
        "#7C3AED"
    )

    rgb = hex_to_rgb(color)
    hsl = hex_to_hsl(color)

    st.markdown(
        f"""
        <div style="
            height:180px;
            background:{color};
            border-radius:16px;
            border:1px solid #ffffff30;
        "></div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### Color Information")

    c1, c2, c3 = st.columns(3)
    c1.metric("HEX", color)
    c2.metric("RGB", str(rgb))
    c3.metric("HSL", str(hsl))

    st.code(
        f"HEX: {color}\nRGB: {rgb}\nHSL: {hsl}",
        language="text"
    )

# ---------- GRADIENT STUDIO ----------
elif page == "Gradient Studio":

    st.markdown("## 🌓 Gradient Studio")
    st.write("Create your own two-color gradient.")

    col1, col2 = st.columns(2)

    with col1:
        color1 = st.color_picker("First Color", "#7C3AED")

    with col2:
        color2 = st.color_picker("Second Color", "#F472B6")

    direction = st.selectbox(
        "Gradient Direction",
        ["to right", "to left", "to bottom", "to top",
         "to bottom right", "to bottom left"]
    )

    gradient = (
        f"linear-gradient({direction}, {color1}, {color2})"
    )

    st.markdown(
        f"""
        <div style="
            height:220px;
            background:{gradient};
            border-radius:18px;
            border:1px solid #ffffff30;
        "></div>
        """,
        unsafe_allow_html=True
    )

    css = f"background: {gradient};"

    st.markdown("### CSS Code")
    st.code(css, language="css")

    st.download_button(
        "⬇️ Download CSS",
        css,
        file_name="colorcraft_gradient.css"
    )

# ---------- FAVORITES ----------
elif page == "My Favorites":

    st.markdown("## ❤️ My Favorite Palettes")

    if not st.session_state.favorites:
        st.info("No saved palettes yet. Generate and save your first palette!")
    else:
        for index, palette in enumerate(
            st.session_state.favorites
        ):
            st.markdown(f"### Palette {index + 1}")

            cols = st.columns(5)

            for i, color in enumerate(palette):
                with cols[i]:
                    st.markdown(
                        f"""
                        <div style="
                            height:100px;
                            background:{color};
                            border-radius:10px;
                        "></div>
                        <p style="text-align:center">
                        <b>{color}</b>
                        </p>
                        """,
                        unsafe_allow_html=True
                    )

            if st.button(
                "🗑️ Delete Palette",
                key=f"delete_{index}"
            ):
                st.session_state.favorites.pop(index)
                st.rerun()

# ---------- FOOTER ----------
st.markdown("---")
st.caption("ColorCraft Studio • Create your own color story. 🎨")
