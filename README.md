# FastHTML with Vercel Speed Insights

A FastHTML application integrated with Vercel Speed Insights for performance monitoring.

## What is FastHTML?

FastHTML is a Python framework for building web applications with a focus on simplicity and developer experience. It uses Python to generate HTML and integrates seamlessly with ASGI servers like Uvicorn.

## What is Vercel Speed Insights?

Vercel Speed Insights helps you understand your application's real-world performance. It tracks:
- **Core Web Vitals**: LCP, FID, CLS metrics
- **Real User Monitoring**: Performance data from actual users
- **Performance Insights**: Actionable recommendations

## Project Structure

```
.
├── app.py                      # Main FastHTML application
├── requirements.txt            # Python dependencies
├── vercel.json                # Vercel deployment configuration
├── SPEED_INSIGHTS_SETUP.md    # Detailed Speed Insights setup guide
├── README.md                   # This file
└── .git/                      # Git repository
```

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run Locally

```bash
python app.py
```

The app will be available at `http://127.0.0.1:8000`

### 3. Deploy to Vercel

```bash
vercel deploy
```

## Speed Insights Integration

Speed Insights is integrated into this FastHTML app through direct script injection. Each route includes:

```python
# Initialize Speed Insights queue
Script(
    """
window.si = window.si || function () { (window.siq = window.siq || []).push(arguments); };
""",
    _type="text/javascript",
),
# Load Speed Insights tracking script
Script(
    src="/_vercel/speed-insights/script.js",
    defer=True,
    _async=True,
),
```

This approach works for FastHTML because it:
1. Initializes the `window.si` function that Speed Insights uses
2. Loads the Speed Insights tracking script from Vercel's infrastructure
3. Allows Speed Insights to collect performance metrics from real users

### Enabling Speed Insights

1. Create a Vercel project: https://vercel.com/new
2. In the Vercel dashboard, go to your project's **Speed Insights** tab
3. Click **Enable**
4. Deploy your app: `vercel deploy`

For detailed setup instructions, see [SPEED_INSIGHTS_SETUP.md](./SPEED_INSIGHTS_SETUP.md).

## Routes

- **`/`** - Homepage with introduction to Speed Insights
- **`/about`** - About page demonstrating multiple routes with Speed Insights

## Development

### Requirements

- Python 3.8+
- FastHTML

### Development Server

```bash
python app.py
```

### Code Style

The application follows PEP 8 conventions and includes docstrings for all functions.

## Deployment

### Vercel Deployment

The project includes a `vercel.json` configuration for Vercel deployment:

```json
{
  "buildCommand": "pip install -r requirements.txt",
  "framework": "fasthtml",
  "outputDirectory": "."
}
```

### Deploying with Git

1. Push your code to GitHub
2. Connect your repository to Vercel: https://vercel.com/new
3. Vercel will automatically deploy on every push to main

### Deploying with CLI

```bash
vercel deploy
```

## Learning Resources

### FastHTML
- [FastHTML GitHub](https://github.com/AnswerDotAI/fasthtml)
- [FastHTML Documentation](https://docs.answer.ai/fasthtml/)

### Vercel Speed Insights
- [Speed Insights Overview](/docs/speed-insights)
- [Speed Insights Package](/docs/speed-insights/package)
- [Metrics Guide](/docs/speed-insights/metrics)
- [Privacy and Compliance](/docs/speed-insights/privacy-policy)

## Support

For issues or questions:
- FastHTML: [GitHub Issues](https://github.com/AnswerDotAI/fasthtml/issues)
- Vercel Speed Insights: [Vercel Support](https://vercel.com/support)

## License

This project is open source and available under the MIT License.
