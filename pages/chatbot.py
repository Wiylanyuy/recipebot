import streamlit as st
import os
import json
from recipe_parser import get_meal_names, get_recipe_details

# Load meal descriptions
MEAL_DESCRIPTIONS_FILE = "meal_descriptions.json"
meal_descriptions = {}
if os.path.exists(MEAL_DESCRIPTIONS_FILE):
    with open(MEAL_DESCRIPTIONS_FILE, "r", encoding="utf-8") as f:
        meal_descriptions = json.load(f)
else:
    st.warning(f"Meal descriptions file '{MEAL_DESCRIPTIONS_FILE}' not found. Please ensure it exists.")

# Enforce authentication
if "logged_in" not in st.session_state or not st.session_state["logged_in"]:
    st.warning("Please sign in to access the chatbot.")
    st.switch_page("pages/signin.py")

# Mapping for image filenames to desired meal names/labels
image_label_map = {
    "Beignet-Haricot.jpg": "Puff Puff and Beans",
    "Cameroonian-Soya-1.jpg": "Soya (Skewered Meat)",
    "Egusi-Puddingjpg.jpg": "Egusi Pudding",
    "Fufu-and-Eru.jpg": "Fufu and Eru",
    "Koki-1.jpg": "Koki",
    "Kondre.jpg": "Kondre",
    "Ndo0x": "Ndole",
    "Ndole": "Ndole",
    "Njama-Njama-1.jpg": "Njamah Njamah",
    "Okro-Soup-1.jpg": "Okro Soup",
    "Poulet-DG-1.jpg": "Poulet DG"
}

st.set_page_config(page_title="Cameroonian Nutrition Chatbot", page_icon="🍲")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("Cameroonian Nutrition Chatbot")

# Display logout button in sidebar
with st.sidebar:
    st.write(f"Welcome, {st.session_state['username']}")
    # New Chat button
    if st.button("✨ New Chat"):
        st.session_state.messages = [] # Clear chat history
        st.session_state.images_shown = IMAGES_PER_PAGE # Reset image display
        st.rerun() # Rerun the app to clear the chat

    if st.button("🚪 Logout"):
        st.session_state["logged_in"] = False
        st.session_state["username"] = None
        st.switch_page("pages/signin.py")

    st.markdown("---") # Separator

    # Chat History
    st.markdown("### 💬 Chat History")
    if st.session_state.messages:
        with st.expander("View History"): # Collapsible history
            for message in reversed(st.session_state.messages): # Display in reverse chronological order
                st.markdown(f"**{message['role'].capitalize()}:** {message['content']}")
    else:
        st.info("No chat history yet.")



# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("Ask me about Cameroonian meals..."):
    # Display user message in chat message container
    st.chat_message("user").markdown(prompt)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    response = ""
    found_description = False
    for meal_name, description in meal_descriptions.items():
        if prompt.lower() in meal_name.lower():
            response = f"Here is the description for **{meal_name}**:\n\n{description}"
            found_description = True
            break
    
    if not found_description:
        response = f"Hello! I am a chatbot focused on Cameroonian local meals. You asked: {prompt}. I couldn't find a specific description for that meal. Please try searching for a meal name from the 'Explore Popular Meals' section."

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        st.markdown(response)
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})

# # --- Original Top Meals Section ---
# # st.markdown("**Or click on a popular meal to get its recipe:**")

# meal_names = get_meal_names()

# # Create columns for buttons to make them appear side-by-side
# cols_text_buttons = st.columns(3)

# for i, meal_name in enumerate(meal_names):
#     with cols_text_buttons[i % 3]:  # Distribute buttons across columns
#         if st.button(meal_name, key=f"meal_btn_{meal_name}"):
#             recipe_details = get_recipe_details(meal_name)
#             if recipe_details:
#                 recipe_response = f"Here is the recipe for **{meal_name}**:\n\n"
#                 recipe_response += f"**Ingredients:**\n{recipe_details['ingredients']}\n\n"
#                 recipe_response += f"**Preparation:**\n{recipe_details['preparation']}"
                
#                 # Add the recipe to the chat history as an assistant message
#                 with st.chat_message("assistant"):
#                     st.markdown(recipe_response)
#                 st.session_state.messages.append({"role": "assistant", "content": recipe_response})
#             else:
#                 error_response = f"Sorry, I couldn't find the recipe for {meal_name}."
#                 with st.chat_message("assistant"):
#                     st.markdown(error_response)
#                 st.session_state.messages.append({"role": "assistant", "content": error_response})


# --- Popular Meals with Images Section (moved to bottom with pagination) ---
st.markdown("## 📸 Explore Popular Meals")

IMAGES_DIR = "images"
IMAGES_PER_PAGE = 4  # Show 4 images at a time

if not os.path.exists(IMAGES_DIR):
    st.warning(f"The '{IMAGES_DIR}' directory was not found. Please create it and add meal images.")
else:
    image_files = [f for f in os.listdir(IMAGES_DIR) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.webp'))]
    image_files.sort()  # Optional: sort alphabetically

    if not image_files:
        st.info(f"No image files found in the '{IMAGES_DIR}' directory.")
    else:
        # Track how many images to show
        if "images_shown" not in st.session_state:
            st.session_state.images_shown = IMAGES_PER_PAGE

        # Display images in rows of 4
        for i in range(0, st.session_state.images_shown, 4):
            cols = st.columns(4)
            for j, col in enumerate(cols):
                if i + j < len(image_files):
                    image_file = image_files[i + j]
                    # Get the base name without the full extension (e.g., "Beignet-Haricot.jpg" from "Beignet-Haricot.jpg.webp")
                    base_image_name = os.path.splitext(image_file)[0] 
                    # Get the final meal name from the map, defaulting to the base_image_name if not found
                    display_meal_name = image_label_map.get(base_image_name, base_image_name)

                    with col:
                        st.image(os.path.join(IMAGES_DIR, image_file), caption=display_meal_name, width=150)
                        if st.button(f"Get {display_meal_name} Description", key=f"img_btn_{display_meal_name}"):
                            description = meal_descriptions.get(display_meal_name)
                            if description:
                                description_response = f"Here is the description for **{display_meal_name}**:\n\n{description}"
                                
                                with st.chat_message("assistant"):
                                    st.markdown(description_response)
                                st.session_state.messages.append({"role": "assistant", "content": description_response})
                            else:
                                error_response = f"Sorry, I couldn't find the description for {meal_name_from_image}."
                                with st.chat_message("assistant"):
                                    st.markdown(error_response)
                                st.session_state.messages.append({"role": "assistant", "content": error_response})

        # "Show More" button
        if st.session_state.images_shown < len(image_files):
            if st.button("Show More"):
                st.session_state.images_shown += IMAGES_PER_PAGE
