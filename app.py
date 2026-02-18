import streamlit as st
from PIL import Image
import time

# --------------------------------
# PAGE SETTINGS
# --------------------------------
st.set_page_config(page_title="Smart Recycling AI", page_icon="♻️")

st.title("♻️ Smart AI Recycling App")
st.write("Scan your waste and let AI guide you to the correct recycling bin.")

# --------------------------------
# CLASSIFICATION FUNCTION
# --------------------------------
def classify_item(item_name):

    name = item_name.lower()

    # 🔵 BLUE BIN (Recyclables)
    if any(word in name for word in
           ["plastic", "bottle", "paper", "cardboard", "metal", "can"]):

        return (
            "Recyclable Material (Plastic / Paper / Metal)",
            "🔵 BLUE BIN",
            "https://www.epa.gov/recycle/how-do-i-recycle-common-recyclables",
            "https://www.nationalgeographic.com/environment/article/plastic-pollution"
        )

    # 🟢 GREEN BIN (Organic)
    elif any(word in name for word in
             ["food", "banana", "apple", "leaves", "leaf"]):

        return (
            "Organic Waste (Food / Leaves)",
            "🟢 GREEN BIN",
            "https://www.epa.gov/recycle/composting-home",
            "https://www.unep.org/explore-topics/food-waste"
        )

    # ⚫ BLACK BIN (Mixed)
    else:
        return (
            "Mixed Waste / Tissue",
            "⚫ BLACK BIN",
            "https://www.epa.gov/recycle/reducing-and-reusing-basics",
            "https://www.worldwildlife.org/threats/waste-and-pollution"
        )

# --------------------------------
# DEMO AI SELECTOR (FOR ACCURATE DEMO)
# --------------------------------
st.subheader("Choose item type (Demo AI Input)")

demo_choice = st.selectbox(
    "Select the scanned item:",
    [
        "Plastic Bottle",
        "Paper",
        "Metal Can",
        "Food Waste",
        "Leaves",
        "Tissue",
        "Mixed Waste"
    ]
)

# --------------------------------
# CAMERA INPUT
# --------------------------------
camera_image = st.camera_input("📸 Scan your waste")

if camera_image:

    image = Image.open(camera_image)
    st.image(image, caption="Scanned Item", use_column_width=True)

    # --------------------------------
    # AI THINKING EFFECT
    # --------------------------------
    thinking = st.empty()

    for i in range(3):
        thinking.write("🤖 AI is analyzing the item" + "." * (i + 1))
        time.sleep(0.7)

    thinking.success("Analysis Complete ✅")

    # --------------------------------
    # CLASSIFICATION RESULT
    # --------------------------------
    material, bin_color, recycle_link, impact_link = classify_item(demo_choice)

    st.subheader("🔍 AI Result")

    st.write(f"**Detected Material:** {material}")
    st.write(f"**Correct Disposal Bin:** {bin_color}")

    # --------------------------------
    # EDUCATIONAL LINKS
    # --------------------------------
    st.subheader("🌍 Learn More")

    st.markdown(
        f"♻️ **How to recycle this material:** [Official Recycling Guide]({recycle_link})"
    )

    st.markdown(
        f"🌱 **Environmental impact:** [Environmental Impact Information]({impact_link})"
    )

    st.success("Please dispose of the item in the correct bin ♻️")

# --------------------------------
# FOOTER
# --------------------------------
st.caption("Demo Smart Recycling AI — Educational Project")
