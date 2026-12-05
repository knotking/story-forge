/* The words and structure of this presentation: the only file to edit for content. What follows the equals sign is strict JSON.
   The slide types, elements, animations and styles are listed in the presentation skill. */
window.DECK = {
  "title": "[Lesson title]",
  "style": "classroom",
  "transition": "slide",
  "build": true,
  "minutes": 30,
  "slides": [
    {
      "type": "title",
      "kicker": "[Subject · class]",
      "title": "[A question the lesson answers]",
      "sub": "[What you will be able to do by the end]",
      "notes": "[Open with the question, not the agenda.]",
      "elements": [
        {
          "kind": "art",
          "art": "bulb",
          "x": 76,
          "y": 18,
          "w": 16,
          "h": 30,
          "anim": "pop"
        }
      ]
    },
    {
      "type": "bullets",
      "title": "By the end you can",
      "items": [
        "[Do this]",
        "[Explain this]",
        "[Use this]"
      ],
      "notes": "[Three things at most, each something a learner could show you.]"
    },
    {
      "type": "image",
      "title": "[Something familiar that leads to the idea]",
      "image": "",
      "alt": "[What the picture shows]",
      "text": "[What do you notice?]",
      "notes": "[Add a picture of your own: Picture in the toolbar. Let them look before you speak.]"
    },
    {
      "type": "process",
      "title": "[The idea, one step at a time]",
      "anim": "pop",
      "steps": [
        {
          "name": "[First]",
          "detail": "[In plain words]"
        },
        {
          "name": "[Then]",
          "detail": "[In plain words]"
        },
        {
          "name": "[So]",
          "detail": "[In plain words]"
        }
      ],
      "notes": "[One step on screen at a time. Press the arrow for each.]"
    },
    {
      "type": "columns",
      "title": "[A worked example]",
      "columns": [
        {
          "heading": "The question",
          "text": "[State it]"
        },
        {
          "heading": "The working",
          "text": "[Show each move]"
        },
        {
          "heading": "The answer",
          "text": "[And how to check it]"
        }
      ],
      "notes": "[Think aloud as you work it.]"
    },
    {
      "type": "quiz",
      "title": "[A quick check: one question]",
      "options": [
        "[A likely wrong answer]",
        "[The right answer]",
        "[A likely wrong answer]",
        "[A likely wrong answer]"
      ],
      "answer": 1,
      "explain": "[Why the right one is right, in one line.]",
      "build": false,
      "notes": "[Tap an answer to show whether it was right. Use the wrong answers people really give.]"
    },
    {
      "type": "poll",
      "title": "[How sure are you now?]",
      "options": [
        "I could teach it",
        "I can do it with help",
        "I am lost"
      ],
      "build": false,
      "notes": "[Hands up; tap or press 1, 2 or 3 to count each.]"
    },
    {
      "type": "bullets",
      "title": "Your turn",
      "items": [
        {
          "text": "[Task one]",
          "detail": "[How long]"
        },
        {
          "text": "[Task two]",
          "detail": "[How long]"
        },
        {
          "text": "[If you finish early]",
          "detail": ""
        }
      ],
      "notes": "[Walk the room.]",
      "elements": [
        {
          "kind": "art",
          "art": "clock",
          "x": 78,
          "y": 56,
          "w": 14,
          "h": 26,
          "anim": "pop"
        }
      ]
    },
    {
      "type": "closing",
      "title": "[The one thing to remember]",
      "cta": "[What to do before next time]",
      "notes": "[Ask a learner to say it back.]",
      "elements": [
        {
          "kind": "art",
          "art": "confetti",
          "x": 60,
          "y": 4,
          "w": 34,
          "h": 50,
          "anim": "fade"
        }
      ]
    }
  ]
};
