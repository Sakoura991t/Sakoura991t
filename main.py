"""
FastHTML application with Vercel Speed Insights integration.

This example demonstrates how to integrate Vercel Speed Insights into a FastHTML application.
Speed Insights is automatically injected into the HTML output through the SpeedInsightsScript component.
"""

from fasthtml.common import *

app, rt = fast_app()


# Speed Insights Script Component
def SpeedInsightsScript():
    """Component that injects Vercel Speed Insights tracking script into HTML."""
    return Script(
        """
window.si = window.si || function () { (window.siq = window.siq || []).push(arguments); };
""",
        src="/_vercel/speed-insights/script.js",
        defer=True,
    )


@rt("/")
def home():
    """Home page with Speed Insights enabled."""
    return Titled(
        "Sakoura991t - Vercel Speed Insights Demo",
        H1("Welcome to Sakoura991t"),
        P("This page has Vercel Speed Insights enabled."),
        P("Performance metrics are being tracked and sent to Vercel."),
        Ul(
            Li("View your Speed Insights dashboard at: https://vercel.com/dashboard"),
            Li("After a few days of visitors, you can explore your metrics"),
            Li("Learn more at: https://vercel.com/docs/speed-insights"),
        ),
    )


@rt("/api/health")
def health():
    """Health check endpoint."""
    return {"status": "ok"}


if __name__ == "__main__":
    # Run the app
    serve()
