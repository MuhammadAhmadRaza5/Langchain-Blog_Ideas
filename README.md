# LangChain Instant Idea Generator

A simple yet powerful tool that generates creative blog post ideas for any topic using Google Gemini AI and LangChain.

## Features

- 🤖 Powered by Google Gemini Pro AI
- 🎨 Beautiful terminal interface with Rich library
- 📝 Generates creative, SEO-friendly blog post ideas
- 🎯 Customizable number of ideas (1-20)
- 💡 Includes content strategy tips
- 🔄 Interactive mode for multiple topics

## Quick Start

1. **Get your Google API Key**:
   - Go to [Google AI Studio](https://aistudio.google.com/)
   - Create an API key for Gemini

2. **Set up environment**:
   ```bash
   cp .env.example .env
   # Edit .env and add your GOOGLE_API_KEY
   ```

3. **Run the generator**:
   ```bash
   python idea_generator.py
   ```

## Usage Example

```
Enter a topic: "sustainable living"
How many ideas: 8

Generated Ideas:
1. "10 Zero-Waste Swaps You Can Make Today for Under $20"
2. "The Complete Beginner's Guide to Starting a Home Compost"
3. "Sustainable Living Myths: What Actually Makes a Difference"
... and more!
```

## Configuration

Edit your `.env` file:
```
GOOGLE_API_KEY=your_api_key_here
MODEL_NAME=gemini-pro
TEMPERATURE=0.8
MAX_IDEAS=10
```

## Project Structure

```
langchain-project/
├── idea_generator.py    # Main application
├── requirements.txt     # Dependencies
├── .env.example        # Environment template
└── README.md           # This file
```

Enjoy creating amazing content ideas! 🚀