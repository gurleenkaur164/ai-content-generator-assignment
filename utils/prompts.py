def blog_prompt(topic):
    return f"""
    Write a detailed, engaging blog article on the topic: "{topic}".
    Include:
    - Catchy introduction
    - Well-structured sections
    - Examples if possible
    - Conclusion
    """

def linkedin_prompt(article):
    return f"""
    Convert the following article into a LinkedIn post.
    Make it:
    - Professional
    - Engaging
    - Add emojis
    - Add 3-5 relevant hashtags
    
    Article:
    {article}
    """

def summary_prompt(article):
    return f"""
    Summarize the following article into 5 concise bullet points:

    {article}
    """