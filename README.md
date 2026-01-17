# Sakoura991t - FastHTML with Vercel Speed Insights

A FastHTML application demonstrating integration with Vercel Speed Insights for performance monitoring.

## Overview

This project shows how to set up and use Vercel Speed Insights with FastHTML to track and monitor Web Vitals and other performance metrics.

## Features

- ✅ FastHTML web application
- ✅ Vercel Speed Insights integration
- ✅ Performance metric tracking
- ✅ Ready for deployment to Vercel

## Prerequisites

- Python 3.8+
- npm (for Vercel CLI)
- Vercel account

## Setup

### Local Development

1. Clone this repository:

```bash
git clone https://github.com/Sakoura991t/Sakoura991t.git
cd Sakoura991t
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the development server:

```bash
python main.py
```

The app will be available at `http://localhost:5000`

### Deploy to Vercel

1. Install Vercel CLI:

```bash
npm install -g vercel
```

2. Deploy:

```bash
vercel deploy
```

3. Enable Speed Insights in the [Vercel dashboard](https://vercel.com/dashboard)

4. After your next deployment, Speed Insights will start collecting data

## Configuration

See [SPEED_INSIGHTS_SETUP.md](./SPEED_INSIGHTS_SETUP.md) for detailed setup and configuration instructions.

## Project Structure

- `main.py` - Main FastHTML application with Speed Insights component
- `package.json` - NPM configuration
- `requirements.txt` - Python dependencies
- `vercel.json` - Vercel deployment configuration
- `SPEED_INSIGHTS_SETUP.md` - Detailed Speed Insights setup guide

## How It Works

Speed Insights is integrated into the FastHTML application through a reusable component:

```python
def SpeedInsightsScript():
    """Component that injects Vercel Speed Insights tracking script into HTML."""
    return Script(
        """
window.si = window.si || function () { (window.siq = window.siq || []).push(arguments); };
""",
        src="/_vercel/speed-insights/script.js",
        defer=True,
    )
```

This component should be included in your base layout or page template to ensure Speed Insights is active on all pages.

## Monitoring Performance

After deployment to Vercel:

1. Go to your [Vercel dashboard](https://vercel.com/dashboard)
2. Select your project
3. Click the **Speed Insights** tab
4. View real-time performance metrics

Speed Insights tracks:
- **Core Web Vitals**: LCP, FID, CLS
- **HTTP Response Time**: Server response performance
- **DNS Lookup Time**: Network latency
- **TCP Connection Time**: Network connection speed
- **TLS Handshake Time**: SSL/TLS overhead
- **Time to First Byte (TTFB)**: Server performance indicator
- **First Contentful Paint (FCP)**: Rendering performance
- **Largest Contentful Paint (LCP)**: Content loading performance
- **Cumulative Layout Shift (CLS)**: Visual stability
- **Next.js Hydration**: React hydration time (if applicable)

## Documentation

- [Vercel Speed Insights Documentation](https://vercel.com/docs/speed-insights)
- [FastHTML Documentation](https://docs.answer.ai/fasthtml/)
- [Web Vitals Guide](https://web.dev/vitals/)

## License

MIT

## Author

Sakoura991t

## Support

For issues and questions:
- Open an issue on [GitHub](https://github.com/Sakoura991t/Sakoura991t/issues)
- Check the [SPEED_INSIGHTS_SETUP.md](./SPEED_INSIGHTS_SETUP.md) guide
- Visit [Vercel Speed Insights Docs](https://vercel.com/docs/speed-insights)
