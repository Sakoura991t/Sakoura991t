# Speed Insights Setup for FastHTML

This guide explains how Speed Insights is integrated into this FastHTML application.

## Prerequisites

- A Vercel account ([sign up for free](https://vercel.com/signup))
- A Vercel project ([create a new project](https://vercel.com/new))
- The Vercel CLI installed:
  ```bash
  pip install vercel
  # or npm/pnpm/yarn/bun
  npm install -g vercel
  ```

## Setup Steps

### 1. Enable Speed Insights in Vercel

On the [Vercel dashboard](/dashboard):
1. Select your Project
2. Navigate to the **Speed Insights** tab
3. Click **Enable** from the dialog

> **Note:** Enabling Speed Insights will add new routes (scoped at `/_vercel/speed-insights/*`) after your next deployment.

### 2. Install Dependencies

This project uses FastHTML. Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Speed Insights Integration in FastHTML

For FastHTML, we use the direct script injection method (similar to the "other" framework approach in the Speed Insights docs).

The Speed Insights script is injected directly into the HTML response:

```python
# In your FastHTML route:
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
```

This is included in both the homepage (`/`) and about page (`/about`) in `app.py`.

### 4. Local Development

Run the application locally:

```bash
python app.py
```

The app will start at `http://127.0.0.1:8000`

### 5. Deploy to Vercel

Deploy using the Vercel CLI:

```bash
vercel deploy
```

Or connect your git repository to Vercel for automatic deployments.

### 6. View Your Data

Once deployed and users have visited your site:

1. Go to your [Vercel dashboard](/dashboard)
2. Select your project
3. Click the **Speed Insights** tab
4. After a few days of visitors, you'll see performance metrics

## How It Works

Speed Insights works by:

1. **Tracking Core Web Vitals**: Measures LCP (Largest Contentful Paint), FID (First Input Delay), and CLS (Cumulative Layout Shift)
2. **Collecting Real User Monitoring (RUM)**: Gathers performance data from actual users
3. **Sending Data to Vercel**: Sends collected metrics to Vercel's infrastructure
4. **Displaying in Dashboard**: Shows insights and recommendations in the Speed Insights dashboard

## Privacy and Compliance

Speed Insights respects privacy and data compliance standards. Learn more about [privacy and compliance](/docs/speed-insights/privacy-policy) with Vercel Speed Insights.

## Further Reading

- [Learn about the `@vercel/speed-insights` package](/docs/speed-insights/package)
- [Learn about metrics](/docs/speed-insights/metrics)
- [Explore pricing](/docs/speed-insights/limits-and-pricing)
- [Troubleshooting](/docs/speed-insights/troubleshooting)
