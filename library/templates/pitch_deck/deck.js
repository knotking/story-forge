/* The words and structure of this presentation: the only file to edit for content. What follows the equals sign is strict JSON.
   The slide types, elements, animations and styles are listed in the presentation skill. */
window.DECK = {
  "title": "[Company name]",
  "style": "keynote",
  "transition": "fade",
  "minutes": 10,
  "build": false,
  "slides": [
    {
      "type": "title",
      "kicker": "[Round or occasion]",
      "title": "[Company name]: [what you do, in one line]",
      "sub": "[Who you are and the date]",
      "notes": "[Say who you are and the one sentence you want them to repeat afterwards.]",
      "elements": [
        {
          "kind": "art",
          "art": "rocket",
          "x": 76,
          "y": 44,
          "w": 16,
          "h": 40,
          "anim": "rise"
        }
      ]
    },
    {
      "type": "bullets",
      "title": "[The problem, said as the customer would say it]",
      "build": true,
      "items": [
        {
          "text": "[Who has it]",
          "detail": "[How many, how often]"
        },
        {
          "text": "[What it costs them]",
          "detail": "[Time, money or risk, with your source]"
        },
        {
          "text": "[Why today's answers fall short]",
          "detail": ""
        }
      ],
      "notes": "[Tell one real story of a person with this problem.]"
    },
    {
      "type": "stat",
      "title": "[The size of the problem in one number]",
      "stats": [
        {
          "value": "[0]",
          "label": "[what the number counts, and where it comes from]"
        }
      ],
      "source": "[Source]",
      "notes": "[Only a number you can show the source for.]"
    },
    {
      "type": "process",
      "title": "[How your answer works, in three steps]",
      "build": true,
      "anim": "pop",
      "steps": [
        {
          "name": "[Step one]",
          "detail": "[What the customer does]"
        },
        {
          "name": "[Step two]",
          "detail": "[What happens]"
        },
        {
          "name": "[Step three]",
          "detail": "[What they get]"
        }
      ],
      "notes": "[Show it, do not describe it. A demo or a picture belongs here.]"
    },
    {
      "type": "compare",
      "title": "[Why you, not the alternative]",
      "left": {
        "heading": "[The usual way]",
        "items": [
          "[A limit]",
          "[A limit]",
          "[A limit]"
        ]
      },
      "right": {
        "heading": "[Your way]",
        "items": [
          "[A benefit]",
          "[A benefit]",
          "[A benefit]"
        ]
      },
      "highlight": "right",
      "notes": "[Be fair to the alternative; the room knows it.]"
    },
    {
      "type": "chart",
      "title": "[What your numbers show so far]",
      "chart": "bar",
      "labels": [
        "[Q1]",
        "[Q2]",
        "[Q3]",
        "[Q4]"
      ],
      "series": [
        {
          "name": "[What is measured]",
          "values": [
            1,
            2,
            3,
            4
          ]
        }
      ],
      "unit": "",
      "source": "[Your own records, with the dates]",
      "notes": "[Replace the sample numbers with real ones, or delete this slide. Never show invented figures.]"
    },
    {
      "type": "columns",
      "title": "[The team that will do it]",
      "columns": [
        {
          "heading": "[Name]",
          "text": "[Role, and the one thing that makes them right for it]"
        },
        {
          "heading": "[Name]",
          "text": "[Role, and why]"
        },
        {
          "heading": "[Name]",
          "text": "[Role, and why]"
        }
      ],
      "notes": "[Past results, not job titles.]"
    },
    {
      "type": "timeline",
      "title": "[Where the next year goes]",
      "events": [
        {
          "when": "[Now]",
          "what": "[Where you are]"
        },
        {
          "when": "[+3 months]",
          "what": "[Milestone]"
        },
        {
          "when": "[+6 months]",
          "what": "[Milestone]"
        },
        {
          "when": "[+12 months]",
          "what": "[Milestone]"
        }
      ],
      "notes": "[Milestones someone could check.]"
    },
    {
      "type": "closing",
      "title": "[The ask: what you need and what it buys]",
      "cta": "[The one thing you want them to do]",
      "items": [
        "[Amount or commitment]",
        "[What it pays for]",
        "[When you need it]"
      ],
      "notes": "[Stop talking after the ask.]",
      "elements": [
        {
          "kind": "art",
          "art": "target",
          "x": 74,
          "y": 20,
          "w": 18,
          "h": 34,
          "anim": "pop"
        }
      ]
    }
  ]
};
