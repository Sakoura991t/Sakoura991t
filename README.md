# Sakoura991t - FastHTML with Vercel Web Analytics

A FastHTML application configured with **Vercel Web Analytics** to track visitor behavior, page views, and performance metrics.

## 🚀 Getting Started with Vercel Web Analytics

This guide walks you through enabling and using Vercel Web Analytics on this FastHTML project.

### Prerequisites

- A [Vercel account](https://vercel.com/signup) (free tier available)
- A [Vercel project](https://vercel.com/new)
- The [Vercel CLI installed](https://vercel.com/docs/cli):
  ```bash
  npm install -g vercel
  ```
- Python 3.8 or later
- FastHTML framework

### Step 1: Enable Web Analytics in Vercel Dashboard

1. Go to [Vercel Dashboard](https://vercel.com/dashboard)
2. Select your Project
3. Click the **Analytics** tab
4. Click **Enable** to enable Web Analytics

> **💡 Note:** Enabling Web Analytics will add new routes (scoped at `/_vercel/insights/*`) after your next deployment.

### Step 2: Install Dependencies

Clone this repository and install the required dependencies:

```bash
# Install Python dependencies
pip install -r requirements.txt

# Or using the project setup
pip install -e .
```

### Step 3: Understanding the Analytics Implementation

This FastHTML application uses the **HTML script injection** implementation approach, which is ideal for Python-based web frameworks.

#### How Analytics is Integrated

The analytics tracking is implemented through two components:

**1. Analytics Script Function** (`main.py`):
```python
def analytics_script():
    """Render Vercel Web Analytics script for FastHTML applications."""
    return Raw("""
    <script>
        window.va = window.va || function () { 
            (window.vaq = window.vaq || []).push(arguments); 
        };
    </script>
    <script defer src="/_vercel/insights/script.js"></script>
    """)
```

**2. Layout Integration** (`main.py`):
```python
def create_layout(*children):
    """Create a standard layout with Vercel Web Analytics integration."""
    return Html(
        Head(
            Meta(charset="utf-8"),
            Meta(name="viewport", content="width=device-width, initial-scale=1"),
            # ... other tags ...
            analytics_script(),  # Analytics enabled here
        ),
        Body(
            # ... your content ...
        )
    )
```

### Step 4: Deploy to Vercel

Deploy your FastHTML app to Vercel:

```bash
vercel deploy
```

During deployment:
1. Log in to your Vercel account (if not already logged in)
2. Confirm the deployment configuration
3. The app will be built and deployed to a live URL

Once deployed, the analytics tracking will automatically start collecting data.

### Step 5: View Your Analytics Data

Once your app is deployed and has received some traffic:

1. Go to [Vercel Dashboard](https://vercel.com/dashboard)
2. Select your project
3. Click the **Analytics** tab
4. Explore the data:
   - **Visitor Analytics**: Page views, unique visitors, bounce rate
   - **Web Vitals**: Core Web Vitals including LCP, FID, CLS
   - **Device & Browser**: Traffic breakdown by device and browser
   - **Traffic Sources**: Referrer information

> **💡 Note:** It may take a few minutes for data to appear in the dashboard after your first deployment.

## 🛠️ Local Development

To run this app locally:

```bash
python main.py
```

The app will be available at `http://localhost:5001`

### Features

- **Home Page** (`/`): Overview of the analytics setup
- **Code View** (`/code`): Shows the implementation code
- **About Page** (`/about`): Deployment instructions and project info
- **API Endpoint** (`/api/analytics-status`): Returns analytics configuration status

## 📊 What Gets Tracked

Vercel Web Analytics automatically tracks:

- ✅ **Page Views**: Every page load is recorded
- ✅ **Unique Visitors**: Tracked via anonymous identifiers
- ✅ **Core Web Vitals**: LCP, FID, CLS metrics
- ✅ **Device Information**: Desktop, mobile, tablet detection
- ✅ **Browser Information**: Browser type and version
- ✅ **Traffic Sources**: Referrers and campaign data
- ✅ **Custom Events**: (Pro/Enterprise plans) Track specific user interactions

## 🔐 Privacy & Compliance

Vercel Web Analytics is designed with privacy in mind:

- **No personally identifiable information (PII)** is collected
- **Compliant with GDPR, CCPA, and other privacy regulations**
- **No cookies** are set by default
- **Data is anonymized** and cannot be traced back to individuals
- **Full GDPR compliance** without needing consent banners

For more details, see [Vercel Analytics Privacy Policy](https://vercel.com/docs/analytics/privacy-policy)

## 📝 Implementation Notes

### Why HTML Script Injection?

FastHTML is a Python framework that generates HTML. The HTML script injection approach is ideal because:

1. **Simple Integration**: Just add the script tags to the page head
2. **No Dependencies**: No need for a Node.js `@vercel/analytics` package
3. **Framework Agnostic**: Works with any Python web framework
4. **Zero Configuration**: Set it and forget it

### Environment Variables

If you need to customize the analytics behavior, you can create a `.env` file:

```env
ANALYTICS_ENABLED=true
VERCEL_ENV=production
```

Then load it in your app:
```python
from dotenv import load_dotenv
import os

load_dotenv()
analytics_enabled = os.getenv("ANALYTICS_ENABLED", "true") == "true"
```

## 🚀 Next Steps

Now that you have Vercel Web Analytics set up, explore:

1. **[Analytics Dashboard](https://vercel.com/dashboard)**: View real-time data
2. **[Custom Events](https://vercel.com/docs/analytics/custom-events)**: Track user interactions (Pro/Enterprise)
3. **[Filtering Data](https://vercel.com/docs/analytics/filtering)**: Filter by device, browser, country, etc.
4. **[Performance Optimization](https://vercel.com/docs/performance)**: Improve Core Web Vitals
5. **[Troubleshooting Guide](https://vercel.com/docs/analytics/troubleshooting)**: Solve common issues

## 🐛 Troubleshooting

### Analytics not showing data?

1. **Check deployment**: Ensure your app is deployed on Vercel
2. **Verify enablement**: Analytics must be enabled in Vercel dashboard
3. **Check browser console**: Look for errors in the browser DevTools console
4. **Network tab**: You should see a request to `/_vercel/insights/view` when you visit a page

### Local development doesn't track?

This is expected. Vercel Web Analytics only works on Vercel deployments. The scripts won't trigger on `localhost`.

### Data appears with delay?

Analytics data usually appears within a few minutes but may take up to 24 hours for historical data to fully populate.

## 📚 Resources

- **[Vercel Analytics Documentation](https://vercel.com/docs/analytics/getting-started)**
- **[FastHTML Documentation](https://docs.fastht.ml/)**
- **[Vercel CLI Documentation](https://vercel.com/docs/cli)**
- **[@vercel/analytics Package](https://www.npmjs.com/package/@vercel/analytics)** (for JavaScript frameworks)

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Feel free to fork this repository and submit pull requests with improvements!

## 📞 Support

For issues or questions:

- **Vercel Support**: https://vercel.com/support
- **FastHTML Discussions**: https://github.com/AnswerDotAI/fasthtml/discussions
- **GitHub Issues**: Feel free to open an issue on this repository

---

**Happy tracking! 📊**
