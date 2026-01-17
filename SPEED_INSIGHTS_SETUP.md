# Vercel Speed Insights Setup Guide for FastHTML

This guide explains how to enable and use Vercel Speed Insights with a FastHTML application.

## Prerequisites

- A Vercel account. If you don't have one, you can [sign up for free](https://vercel.com/signup).
- A Vercel project. If you don't have one, you can [create a new project](https://vercel.com/new).
- The Vercel CLI installed:

```bash
npm install -g vercel
```

## Setup Steps

### 1. Enable Speed Insights in Vercel

1. Go to the [Vercel dashboard](https://vercel.com/dashboard)
2. Select your Project
3. Click the **Speed Insights** tab
4. Click **Enable** in the dialog

> **Note:** Enabling Speed Insights will add new routes (scoped at `/_vercel/speed-insights/*`) after your next deployment.

### 2. Add Speed Insights to Your FastHTML Application

FastHTML is a Python framework that generates HTML. Since we're generating HTML server-side, we need to ensure the Speed Insights tracking script is included in all pages.

There are two approaches:

#### Approach 1: Global Script in Layout Component (Recommended)

Create a reusable component that adds the Speed Insights script to your HTML:

```python
from fasthtml.common import *

def SpeedInsightsScript():
    """Component that injects Vercel Speed Insights tracking script into HTML."""
    return Script(
        """
window.si = window.si || function () { (window.siq = window.siq || []).push(arguments); };
""",
        src="/_vercel/speed-insights/script.js",
        defer=True,
    )

def BaseLayout(content):
    """Base layout component that includes Speed Insights."""
    return Html(
        Head(
            Meta(charset="utf-8"),
            Meta(name="viewport", content="width=device-width, initial-scale=1"),
            Title("My App"),
        ),
        Body(
            content,
            SpeedInsightsScript(),  # Add Speed Insights script before closing body tag
        ),
    )
```

Then use it in your routes:

```python
@rt("/")
def home():
    return BaseLayout(
        Div(
            H1("Welcome"),
            P("Your content here"),
        )
    )
```

#### Approach 2: Direct HTML Inclusion

If you're using a template system or custom HTML, include the script tags directly before the closing `</body>` tag:

```html
<script>
  window.si = window.si || function () { (window.siq = window.siq || []).push(arguments); };
</script>
<script defer src="/_vercel/speed-insights/script.js"></script>
</body>
```

### 3. Deploy Your App to Vercel

```bash
# Using Vercel CLI
vercel deploy

# Or connect your git repository for automatic deployments
```

### 4. View Your Data in the Dashboard

Once your app is deployed and users have visited your site:

1. Go to your [Vercel dashboard](https://vercel.com/dashboard)
2. Select your project
3. Click the **Speed Insights** tab

After a few days of visitors, you'll be able to start exploring your metrics.

## Important Notes

- **Verification**: If everything is set up correctly, you should see the `/_vercel/speed-insights/script.js` script being requested when you inspect your browser's Network tab.

- **Environment Variables**: Speed Insights requires no additional configuration. It works automatically once enabled and deployed.

- **Privacy**: Speed Insights collects Web Vitals and other performance metrics. See [Vercel's privacy policy](https://vercel.com/legal/privacy) for more details.

- **Deployment Required**: Speed Insights only works on Vercel deployments. It won't work on localhost or other hosting platforms.

## Troubleshooting

- **Script not loading**: Ensure your project is deployed to Vercel and Speed Insights is enabled in the dashboard.
- **No data appearing**: Give it a few hours for data to appear. Ensure users are actually visiting your site.
- **404 errors for script**: Make sure your next deployment has completed after enabling Speed Insights.

## Next Steps

- [Learn more about Speed Insights metrics](https://vercel.com/docs/speed-insights/metrics)
- [Configure beforeSend to filter sensitive data](https://vercel.com/docs/speed-insights/package#beforesend)
- [Read about privacy and compliance](https://vercel.com/docs/speed-insights/privacy-policy)
- [Explore pricing and limits](https://vercel.com/docs/speed-insights/limits-and-pricing)

## Example: Complete FastHTML App with Speed Insights

See `main.py` for a complete working example of a FastHTML application with Speed Insights enabled.

To run locally:

```bash
pip install -r requirements.txt
python main.py
```

Then visit http://localhost:5000 in your browser.

To deploy to Vercel:

```bash
vercel deploy
```
