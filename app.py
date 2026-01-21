"""
FastHTML application with Vercel Speed Insights integration.

This app demonstrates how to integrate Vercel Speed Insights with FastHTML
following the Speed Insights documentation.
"""

from fasthtml.common import *

# Create the FastHTML app
app, rt = fast_app()


@rt("/")
def homepage():
    """Home page with Speed Insights integration."""
    return Html(
        Head(
            Title("FastHTML with Speed Insights"),
            Meta(name="viewport", content="width=device-width, initial-scale=1"),
        ),
        Body(
            H1("Welcome to FastHTML with Speed Insights"),
            P("This application has Vercel Speed Insights enabled."),
            P("Speed Insights tracks your application's performance metrics."),
            Ul(
                Li("Web Vitals (LCP, FID, CLS)"),
                Li("Real User Monitoring (RUM)"),
                Li("Performance insights and recommendations"),
            ),
            Br(),
            A("Visit Vercel Speed Insights Documentation", href="https://vercel.com/docs/speed-insights"),
            # Speed Insights script - injected at the end of the body
            Script(
                """
window.si = window.si || function () { (window.siq = window.siq || []).push(arguments); };
""",
                _type="text/javascript",
            ),
            Script(
                src="/_vercel/speed-insights/script.js",
                defer=True,
                _async=True,
            ),
        ),
    )


@rt("/about")
def about():
    """About page demonstrating multiple routes."""
    return Html(
        Head(
            Title("About - FastHTML with Speed Insights"),
            Meta(name="viewport", content="width=device-width, initial-scale=1"),
        ),
        Body(
            H1("About This Application"),
            P("This FastHTML application demonstrates Speed Insights integration."),
            A("Back to Home", href="/"),
            # Speed Insights script
            Script(
                """
window.si = window.si || function () { (window.siq = window.siq || []).push(arguments); };
""",
                _type="text/javascript",
            ),
            Script(
                src="/_vercel/speed-insights/script.js",
                defer=True,
                _async=True,
            ),
        ),
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
