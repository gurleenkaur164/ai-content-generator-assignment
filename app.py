from fastapi import FastAPI
from services.generator import generate_text
from utils.prompts import blog_prompt, linkedin_prompt, summary_prompt

app = FastAPI()

@app.get("/")
def home():
    return {"message": "AI Content Generator using Groq 🚀"}

@app.post("/generate")
def generate_content(topic: str):
    
    # Step 1: Generate Blog
    blog = generate_text(blog_prompt(topic))
    
    # Step 2: Convert to LinkedIn Post
    linkedin = generate_text(linkedin_prompt(blog))
    
    # Step 3: Generate Summary
    summary = generate_text(summary_prompt(blog))
    
    return {
        "topic": topic,
        "blog": blog,
        "linkedin_post": linkedin,
        "summary": summary
    }