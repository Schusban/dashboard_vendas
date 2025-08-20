import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Dashboard Power BI", layout="wide")

st.title("📊 Dashboard de Vendas - Power BI")

# Link do Power BI (Publicar na Web)
powerbi_url = "https://app.powerbi.com/view?r=eyJrIjoiNDMzY2VhZWMtZTI5Yi00NjAzLTk5MjItYzBjY2QzN2E3Y2QzIiwidCI6IjY1OWNlMmI4LTA3MTQtNDE5OC04YzM4LWRjOWI2MGFhYmI1NyJ9"

# Exibe o Power BI como iframe
components.iframe(src=powerbi_url, width=1200, height=700, scrolling=True)