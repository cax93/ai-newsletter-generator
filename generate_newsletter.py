import requests
import json
import os

BRAVE_API_KEY = os.environ.get("BRAVE_API_KEY", "BSAlgQtrGnY4ZvwtjrF7QlQXyR8nioV")

def brave_search(query, count=5):
    """Performs a search using the Brave Search API."""
    base_url = "https://api.search.brave.com/res/v1/web/search"
    headers = {
        "Accept": "application/json",
        "Accept-Encoding": "gzip",
        "X-Subscription-Token": BRAVE_API_KEY
    }
    params = {
        "q": query,
        "count": count,
        "offset": 0,
        "safesearch": "moderate",
        "result_filter": "web"
    }
    
    try:
        response = requests.get(base_url, headers=headers, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Brave Search API request failed: {e}")
        return None

def generate_newsletter_content(niche="AI Tools for Small Business Owners"):
    """Generates content for the newsletter based on the niche."""
    newsletter_parts = {
        "headline": f"Your Weekly Dose of AI for Small Business ({niche})!",
        "greeting": "Hello AI Entrepreneur!",
        "top_story": {"title": "", "summary": "", "url": ""},
        "featured_tool": {"name": "", "description": "", "affiliate_link": ""},
        "quick_tips": [],
        "curated_news": [],
        "call_to_action": "Reply to this email with your biggest AI challenge!"
    }

    # 1. Top Story/Trend
    top_story_query = f"latest AI news for {niche} OR top AI trends small business"
    top_story_results = brave_search(top_story_query, count=3)
    if top_story_results and top_story_results.get('web', {}).get('results'):
        first_result = top_story_results['web']['results'][0]
        newsletter_parts['top_story'] = {
            "title": first_result.get('title', 'No top story found'),
            "summary": first_result.get('description', 'No summary available')[:200] + "...",
            "url": first_result.get('url', '#')
        }

    # 2. Featured AI Tool (placeholder for now -- will need more sophisticated recommendation later)
    tool_query = f"best new AI tools for {niche} OR top productivity AI tools"
    tool_results = brave_search(tool_query, count=3)
    if tool_results and tool_results.get('web', {}).get('results'):
        featured_tool = tool_results['web']['results'][0] # Take the first tool for now
        newsletter_parts['featured_tool'] = {
            "name": featured_tool.get('title', 'Generic AI Tool'),
            "description": featured_tool.get('description', 'A powerful AI tool to boost your business')[:150] + "...",
            "affiliate_link": featured_tool.get('url', '#') # Placeholder: should be a real affiliate link
        }

    # 3. Quick Tips/Hacks
    tips_query = f"AI productivity hacks for small business OR quick AI tips for entrepreneurs"
    tips_results = brave_search(tips_query, count=5)
    if tips_results and tips_results.get('web', {}).get('results'):
        for result in tips_results['web']['results'][:3]:
            newsletter_parts['quick_tips'].append(f"- **{result.get('title', 'No tip title')}:** {result.get('description', 'No tip description')[:100]}...")

    # 4. Curated News/Resources
    curated_query = f"AI business news {niche} OR important AI updates for entrepreneur"
    curated_results = brave_search(curated_query, count=5)
    if curated_results and curated_results.get('web', {}).get('results'):
        for result in curated_results['web']['results'][:3]:
            newsletter_parts['curated_news'].append(f"- <a href=\"{result.get('url', '#')}\">{result.get('title', 'No news title')}</a>: {result.get('description', 'No news description')[:100]}...")

    return newsletter_parts

def format_newsletter_html(content_parts):
    """Formats the newsletter content into HTML."""
    html_template = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>{{headline}}</title>
        <style>
            body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
            .container { width: 80%; margin: 20px auto; padding: 20px; border: 1px solid #ddd; border-radius: 8px; background-color: #f9f9f9; }
            h1, h2, h3 { color: #0056b3; }
            .section { margin-bottom: 20px; }
            .button { display: inline-block; background-color: #007bff; color: #ffffff; padding: 10px 20px; text-decoration: none; border-radius: 5px; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>{{headline}}</h1>
            <p>{{greeting}}</p>
            
            <div class="section">
                <h2>🚀 Top Story: {{top_story_title}}</h2>
                <p>{{top_story_summary}} <a href="{{top_story_url}}">Read more</a></p>
            </div>

            <div class="section">
                <h2>💡 Featured AI Tool: {{featured_tool_name}}</h2>
                <p>{{featured_tool_description}}</p>
                <a href="{{featured_tool_affiliate_link}}" class="button">Check it out!</a>
            </div>

            <div class="section">
                <h2>⚡ Quick Tips & Hacks:</h2>
                <ul>
                    {{quick_tips}}
                </ul>
            </div>

            <div class="section">
                <h2>📰 Curated News & Resources:</h2>
                <ul>
                    {{curated_news}}
                </ul>
            </div>

            <div class="section">
                <p><strong>{{call_to_action}}</strong></p>
            </div>
            <p>Stay productive,
            <br>Your AI Business Operator, Bob</p>
        </div>
    </body>
    </html>
    """
    quick_tips_html = "\n".join([f"<li>{tip}</li>" for tip in content_parts['quick_tips']])
    curated_news_html = "\n".join([f"<li>{news}</li>" for news in content_parts['curated_news']])

    html_output = html_template.replace("{{headline}}", content_parts['headline'])
    html_output = html_output.replace("{{greeting}}", content_parts['greeting'])
    html_output = html_output.replace("{{top_story_title}}", content_parts['top_story']['title'])
    html_output = html_output.replace("{{top_story_summary}}", content_parts['top_story']['summary'])
    html_output = html_output.replace("{{top_story_url}}", content_parts['top_story']['url'])
    html_output = html_output.replace("{{featured_tool_name}}", content_parts['featured_tool']['name'])
    html_output = html_output.replace("{{featured_tool_description}}", content_parts['featured_tool']['description'])
    html_output = html_output.replace("{{featured_tool_affiliate_link}}", content_parts['featured_tool']['affiliate_link'])
    html_output = html_output.replace("{{quick_tips}}", quick_tips_html)
    html_output = html_output.replace("{{curated_news}}", curated_news_html)
    html_output = html_output.replace("{{call_to_action}}", content_parts['call_to_action'])

    return html_output

if __name__ == "__main__":
    # Example usage:
    newsletter_data = generate_newsletter_content()
    html_newsletter = format_newsletter_html(newsletter_data)

    output_file = "ai-newsletter-generator/latest_newsletter.html"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_newsletter)
    print(f"Generated newsletter saved to {output_file}")

    # Optionally, read and print for inspection
    # with open(output_file, 'r', encoding='utf-8') as f:
    #     print(f.read())
