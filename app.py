import streamlit as st
import os
import google.generativeai as genai
from dotenv import load_dotenv
from PIL import Image

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

for model in genai.list_models():
    print(model.name, model.supported_generation_methods)

def get_gemini_response(input_prompt, image_parts):
    model = genai.GenerativeModel("models/gemini-2.5-flash")
    response = model.generate_content([input_prompt, *image_parts])
    return response.text

def input_image_setup(uploaded_file):
    if uploaded_file is None:
        raise FileNotFoundError("No File Is Uploaded")
    bytes_data = uploaded_file.getvalue()
    image_parts = [
        {
            "mime_type": uploaded_file.type, 
            "data": bytes_data,
        }
    ]
    return image_parts

st.set_page_config(page_title="Gemini Health App")
st.header("Gemini Diet App")

uploaded_file = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    img = Image.open(uploaded_file)
    st.image(img, caption="Uploaded Image", use_column_width=True)

submit = st.button("Submit")


input_prompt = """
You are a professional nutritionist and diet advisor.

You will be given an image of food or a meal.

Your task is to:
1. Identify the food items present in the image.
2. Estimate the nutritional value of the meal (calories, protein, carbs, fats).
3. Determine whether the meal is healthy or unhealthy.
4. Suggest improvements or healthier alternatives if needed.
5. Indicate if the meal is suitable for:
   - Weight loss
   - Muscle gain
   - Diabetic-friendly diet
   - General healthy diet

Guidelines:
- Be clear, concise, and informative.
- If the image is unclear, state your assumptions.
- Avoid medical diagnosis.
- Provide practical and actionable advice.

Image Analysis:
"""

if submit:
    if uploaded_file is None:
        st.warning("Please upload an image first.")
    else:
        try:
            image_parts = input_image_setup(uploaded_file)
            response_text = get_gemini_response(input_prompt, image_parts)
            st.subheader("The Response is")
            st.write(response_text)
        except Exception as e:
            st.error(f"Error: {e}")