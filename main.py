import json
from datetime import datetime
from fasthtml.common import *
from fasthtml.xtend import A, Img

app, rt = fast_app(
    title="Sakoura991t - FastHTML with Vercel Web Analytics",
    description="A FastHTML application with integrated Vercel Web Analytics",
)


def analytics_script():
    """Render Vercel Web Analytics script for FastHTML applications.
    
    This function returns the necessary script tags to enable Vercel Web Analytics
    tracking on the application. Since FastHTML is a Python framework that generates
    HTML, we use the plain HTML implementation approach.
    
    For more details, see: https://vercel.com/docs/analytics/getting-started
    """
    return Raw("""
    <script>
        window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); };
    </script>
    <script defer src="/_vercel/insights/script.js"></script>
    """)


def create_layout(*children):
    """Create a standard layout with Vercel Web Analytics integration."""
    return Html(
        Head(
            Meta(charset="utf-8"),
            Meta(name="viewport", content="width=device-width, initial-scale=1"),
            Title("Sakoura991t - FastHTML with Vercel Web Analytics"),
            Style("""
                * { margin: 0; padding: 0; box-sizing: border-box; }
                body {
                    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    min-height: 100vh;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                }
                .container {
                    background: white;
                    border-radius: 12px;
                    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
                    padding: 40px;
                    max-width: 600px;
                    width: 90%;
                }
                h1 {
                    color: #333;
                    margin-bottom: 20px;
                    font-size: 28px;
                }
                p {
                    color: #666;
                    line-height: 1.6;
                    margin-bottom: 15px;
                }
                .status {
                    background: #f0f9ff;
                    border-left: 4px solid #3b82f6;
                    padding: 15px;
                    border-radius: 4px;
                    margin: 20px 0;
                }
                .status.success {
                    background: #f0fdf4;
                    border-left-color: #22c55e;
                }
                .code {
                    background: #f5f5f5;
                    padding: 12px;
                    border-radius: 6px;
                    font-family: 'Monaco', 'Courier New', monospace;
                    font-size: 14px;
                    overflow-x: auto;
                    margin: 10px 0;
                }
                .links {
                    display: flex;
                    gap: 10px;
                    margin-top: 20px;
                    flex-wrap: wrap;
                }
                a {
                    display: inline-block;
                    padding: 10px 20px;
                    background: #667eea;
                    color: white;
                    text-decoration: none;
                    border-radius: 6px;
                    transition: background 0.3s;
                }
                a:hover {
                    background: #764ba2;
                }
            """),
            analytics_script(),
        ),
        Body(
            Div(
                *children,
                cls="container"
            )
        )
    )


@rt("/")
def home():
    """Home page - displays analytics setup information."""
    return create_layout(
        H1("🚀 Vercel Web Analytics Setup"),
        P(
            "Welcome! This FastHTML application has been configured with Vercel Web Analytics. "
            "This page demonstrates how to integrate analytics tracking in a FastHTML project."
        ),
        Div(
            H3("✅ Analytics Enabled"),
            P("Vercel Web Analytics is active on this application."),
            P(
                "When deployed to Vercel and enabled in the dashboard, analytics tracking "
                "will automatically collect visitor data and page views."
            ),
            cls="status success"
        ),
        Div(
            H3("📊 What Gets Tracked"),
            P("With Vercel Web Analytics, you can track:"),
            Ul(
                Li("Page views and unique visitors"),
                Li("Page load times and Core Web Vitals"),
                Li("Traffic sources and referrers"),
                Li("Device and browser information"),
                Li("Custom events (Pro/Enterprise plans)"),
            )
        ),
        Div(
            H3("🔧 Implementation Details"),
            P("This FastHTML application uses the HTML implementation approach:"),
            Div("window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); };", cls="code"),
            Div('&lt;script defer src="/_vercel/insights/script.js"&gt;&lt;/script&gt;', cls="code"),
            P(
                "These scripts are included in the page head via the ",
                Code("analytics_script()"),
                " function."
            )
        ),
        Div(
            H3("📝 Quick Links"),
            Div(
                A("Vercel Analytics Docs", href="https://vercel.com/docs/analytics/getting-started", target="_blank"),
                A("View Code", href="/code"),
                A("About", href="/about"),
                cls="links"
            )
        ),
    )


@rt("/code")
def code_view():
    """Display the analytics implementation code."""
    return create_layout(
        H1("📄 Implementation Code"),
        P("Here's how Vercel Web Analytics is integrated into this FastHTML app:"),
        Div(
            """def analytics_script():
    \"\"\"Render Vercel Web Analytics script for FastHTML.\"\"\"
    return Raw(\"\"\"
    &lt;script&gt;
        window.va = window.va || function () { 
            (window.vaq = window.vaq || []).push(arguments); 
        };
    &lt;/script&gt;
    &lt;script defer src="/_vercel/insights/script.js"&gt;&lt;/script&gt;
    \"\"\")""",
            cls="code"
        ),
        P("This function is called in the layout's Head section:"),
        Div(
            """def create_layout(*children):
    return Html(
        Head(
            # ... other meta tags ...
            analytics_script(),
        ),
        Body(
            # ... your content ...
        )
    )""",
            cls="code"
        ),
        Div(
            A("← Back Home", href="/"),
            cls="links"
        ),
    )


@rt("/about")
def about():
    """About page with deployment instructions."""
    return create_layout(
        H1("ℹ️ About This App"),
        P("This is a FastHTML application with Vercel Web Analytics integration."),
        Div(
            H3("Deployment to Vercel"),
            Ol(
                Li("Install Vercel CLI: ", Code("npm i -g vercel")),
                Li("Run ", Code("vercel deploy"), " in the project directory"),
                Li("Log in to your Vercel account"),
                Li("Enable Web Analytics in the Vercel dashboard for this project"),
                Li("The analytics script will automatically track visitor data after deployment"),
            )
        ),
        Div(
            H3("Local Development"),
            P("To run this app locally:"),
            Div(
                """# Install dependencies
pip install -e .

# Run the app
python main.py""",
                cls="code"
            ),
            P("The app will be available at http://localhost:5001")
        ),
        Div(
            H3("Project Info"),
            P("Framework: ", B("FastHTML")),
            P("Analytics: ", B("Vercel Web Analytics")),
            P("Implementation: ", B("HTML script injection")),
            P("Status: ", B("Ready for deployment ✅")),
        ),
        Div(
            A("← Back Home", href="/"),
            cls="links"
        ),
    )


@rt("/api/analytics-status")
def analytics_status():
    """API endpoint that returns analytics configuration status."""
    return {
        "analytics_enabled": True,
        "implementation": "HTML script injection",
        "script_url": "/_vercel/insights/script.js",
        "timestamp": datetime.now().isoformat(),
        "framework": "FastHTML",
    }


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, reload=True)
