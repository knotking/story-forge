/* The words and structure of this presentation: the only file to edit for content. What follows the equals sign is strict JSON.
   The slide types, elements, animations and styles are listed in the presentation skill. */
window.DECK = {
  "title": "[Product name]",
  "style": "immersive",
  "transition": "zoom",
  "minutes": 12,
  "slides": [
    {
      "type": "title",
      "kicker": "Introducing",
      "title": "[Product name]",
      "sub": "[What it lets people do, in seven words]",
      "notes": "[Pause after the name.]",
      "elements": [
        {
          "kind": "art",
          "art": "orbit",
          "x": 72,
          "y": 14,
          "w": 22,
          "h": 40,
          "anim": "zoom",
          "loop": "float"
        }
      ]
    },
    {
      "type": "quote",
      "title": "Why now",
      "text": "[Something a real customer said about the problem]",
      "by": "[Their name, with their permission]",
      "where": "[Who they are]",
      "notes": "[A real quote, or delete this slide.]"
    },
    {
      "type": "section",
      "title": "[The big idea in a few words]",
      "transition": "cube"
    },
    {
      "type": "columns",
      "title": "Three things it does",
      "build": true,
      "anim": "pop",
      "columns": [
        {
          "heading": "[One]",
          "text": "[What it means for the person using it]"
        },
        {
          "heading": "[Two]",
          "text": "[What it means for them]"
        },
        {
          "heading": "[Three]",
          "text": "[What it means for them]"
        }
      ],
      "notes": ""
    },
    {
      "type": "video",
      "title": "See it work",
      "video": "",
      "caption": "[What the demo shows]",
      "notes": "[Add your demo video: Video in the toolbar. Thirty to ninety seconds.]"
    },
    {
      "type": "compare",
      "title": "[Before and after]",
      "left": {
        "heading": "Before",
        "items": [
          "[How it was]",
          "[How it was]"
        ]
      },
      "right": {
        "heading": "With [Product]",
        "items": [
          "[How it is]",
          "[How it is]"
        ]
      },
      "highlight": "right"
    },
    {
      "type": "stat",
      "title": "[What it costs]",
      "stats": [
        {
          "value": "[Price]",
          "label": "[per what]"
        }
      ],
      "text": "[What is included]",
      "notes": "[The real price, or leave the slide out.]"
    },
    {
      "type": "timeline",
      "title": "When you can have it",
      "events": [
        {
          "when": "[Today]",
          "what": "[What opens]"
        },
        {
          "when": "[Date]",
          "what": "[What ships]"
        },
        {
          "when": "[Date]",
          "what": "[What comes after]"
        }
      ]
    },
    {
      "type": "closing",
      "title": "[Product name]",
      "sub": "[The line from the first slide again]",
      "cta": "[Where to get it]",
      "elements": [
        {
          "kind": "art",
          "art": "confetti",
          "x": 0,
          "y": 0,
          "w": 100,
          "h": 60,
          "anim": "fade",
          "back": true
        }
      ]
    }
  ]
};
