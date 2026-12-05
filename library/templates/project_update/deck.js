/* The words and structure of this presentation: the only file to edit for content. What follows the equals sign is strict JSON.
   The slide types, elements, animations and styles are listed in the presentation skill. */
window.DECK = {
  "title": "[Project] update",
  "style": "corporate",
  "transition": "fade",
  "minutes": 5,
  "slides": [
    {
      "type": "title",
      "kicker": "[Project name]",
      "title": "[The state of it, in one sentence]",
      "sub": "[Period covered]",
      "by": "[Your name]",
      "notes": "[If they read only this slide, would they know how it is going?]"
    },
    {
      "type": "stat",
      "title": "Where it stands",
      "stats": [
        {
          "value": "[0]%",
          "label": "[of the work done]"
        },
        {
          "value": "[0]",
          "label": "[days to the next milestone]"
        },
        {
          "value": "[0]",
          "label": "[open risks]"
        }
      ],
      "notes": "[Real counts from your tracker.]"
    },
    {
      "type": "columns",
      "title": "Since the last update",
      "columns": [
        {
          "heading": "Done",
          "items": [
            "[Finished thing]",
            "[Finished thing]"
          ]
        },
        {
          "heading": "Under way",
          "items": [
            "[Thing, and who has it]",
            "[Thing, and who has it]"
          ]
        },
        {
          "heading": "Next",
          "items": [
            "[Thing, and when]",
            "[Thing, and when]"
          ]
        }
      ],
      "build": true,
      "notes": ""
    },
    {
      "type": "timeline",
      "title": "The plan from here",
      "events": [
        {
          "when": "[Date]",
          "what": "[Milestone]",
          "detail": "[done]"
        },
        {
          "when": "[Date]",
          "what": "[Milestone]",
          "detail": "[on track]"
        },
        {
          "when": "[Date]",
          "what": "[Milestone]",
          "detail": "[at risk]"
        },
        {
          "when": "[Date]",
          "what": "[Finish]",
          "detail": ""
        }
      ],
      "notes": ""
    },
    {
      "type": "table",
      "title": "What could go wrong, and what we are doing",
      "head": [
        "Risk",
        "How likely",
        "What we are doing",
        "Who"
      ],
      "rows": [
        [
          "[Risk]",
          "[High]",
          "[Action]",
          "[Name]"
        ],
        [
          "[Risk]",
          "[Medium]",
          "[Action]",
          "[Name]"
        ],
        [
          "[Risk]",
          "[Low]",
          "[Action]",
          "[Name]"
        ]
      ],
      "notes": "[The risk you would least like to mention goes first.]"
    },
    {
      "type": "chart",
      "title": "[Spend or effort against the plan]",
      "chart": "bar",
      "labels": [
        "[Month 1]",
        "[Month 2]",
        "[Month 3]"
      ],
      "series": [
        {
          "name": "Planned",
          "values": [
            1,
            2,
            3
          ]
        },
        {
          "name": "Actual",
          "values": [
            1,
            2,
            2
          ]
        }
      ],
      "unit": "",
      "source": "[Your records]",
      "notes": "[Replace the sample numbers or delete the slide.]"
    },
    {
      "type": "closing",
      "title": "What I need from you",
      "items": [
        "[A decision, by when]",
        "[A person or a budget]",
        "[Something unblocked]"
      ],
      "cta": "[The decision you need today]",
      "notes": "[Ask plainly.]",
      "elements": [
        {
          "kind": "art",
          "art": "check",
          "x": 76,
          "y": 16,
          "w": 16,
          "h": 30,
          "anim": "draw"
        }
      ]
    }
  ]
};
