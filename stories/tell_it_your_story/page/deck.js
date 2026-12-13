/* The words and structure of this presentation: the only file to edit for content. What follows the equals sign is strict JSON.
   The slide types, elements, animations and styles are listed in the presentation skill. */
window.DECK = {
  "title": "Tell it your story",
  "style": "keynote",
  "footer": "story-forge",
  "slides": [
    {
      "type": "title",
      "kicker": "Introducing story-forge",
      "title": "Tell it your story",
      "sub": "Describe an idea, and get a narrated, animated story you can watch and change.",
      "notes": "For people who have never seen story-forge. By the end they should want to try one story of their own.",
      "elements": [
        {
          "kind": "art",
          "art": "rocket",
          "x": 84,
          "y": 58,
          "w": 11,
          "h": 30,
          "anim": "rise"
        }
      ]
    },
    {
      "type": "bullets",
      "title": "You work by saying what you want",
      "build": true,
      "items": [
        {
          "text": "Describe it",
          "detail": "Who it is about and what happens."
        },
        {
          "text": "Watch it",
          "detail": "The studio shows the result in your browser."
        },
        {
          "text": "Change it",
          "detail": "Type or dictate: \"make it night time\"."
        }
      ],
      "notes": "The chat runs Claude Code on this computer. Every change made in the chat can be undone."
    },
    {
      "type": "process",
      "title": "A film goes from a sentence to a video in five steps",
      "steps": [
        {
          "name": "Describe",
          "detail": "You say what happens."
        },
        {
          "name": "Write",
          "detail": "Claude writes the script and scene."
        },
        {
          "name": "Sound",
          "detail": "Voices and music are made."
        },
        {
          "name": "Preview",
          "detail": "Blender draws frames and a draft."
        },
        {
          "name": "Render",
          "detail": "The finished MP4."
        }
      ],
      "source": "README.md",
      "notes": "This is the path for a 3D film. Other kinds of story skip Blender and are built in their own ways."
    },
    {
      "type": "section",
      "title": "What you can make",
      "sub": "One chat, several kinds of story"
    },
    {
      "type": "stat",
      "title": "There is more than one way to tell it",
      "stats": [
        {
          "value": "12",
          "label": "kinds of story under Add story"
        },
        {
          "value": "8",
          "label": "ready-made sets for 3D films"
        },
        {
          "value": "27",
          "label": "languages with natural voices"
        }
      ],
      "source": "counted in this repository: storyforge/ and .claude/skills/",
      "notes": "The twelve kinds: film, Claymation, tech timeline, story book, cinematic, pixel story, life story, shadow puppet, whiteboard, map story, trailer and presentation."
    },
    {
      "type": "table",
      "title": "Each kind of story ends as something you can use",
      "head": [
        "Kind",
        "What you get"
      ],
      "rows": [
        [
          "Film, Claymation, tech timeline",
          "A narrated 3D video, rendered by Blender"
        ],
        [
          "Story book",
          "An interactive page to steer and tap"
        ],
        [
          "Cinematic",
          "A hand-drawn 2D animated film"
        ],
        [
          "Pixel, life, shadow puppet, whiteboard, map",
          "A narrated video in that drawing style"
        ],
        [
          "Trailer",
          "A short, fast showreel video"
        ],
        [
          "Presentation",
          "A slide deck like this one, with PDF, PowerPoint and video export"
        ]
      ],
      "notes": "This deck is itself one of the kinds."
    },
    {
      "type": "table",
      "title": "Each kind of story ends as something you can use",
      "head": [
        "Kind",
        "What you get"
      ],
      "rows": [
        [
          "Film, Claymation, tech timeline",
          "A narrated 3D video, rendered by Blender"
        ],
        [
          "Story book",
          "An interactive page to steer and tap"
        ],
        [
          "Cinematic",
          "A hand-drawn 2D animated film"
        ],
        [
          "Pixel, life, shadow puppet, whiteboard, map",
          "A narrated video in that drawing style"
        ],
        [
          "Trailer",
          "A short, fast showreel video"
        ],
        [
          "Presentation",
          "A slide deck like this one, with PDF, PowerPoint and video export"
        ]
      ],
      "notes": "This deck is itself one of the kinds."
    },
    {
      "type": "image",
      "title": "The same studio draws very different pictures",
      "images": [
        {
          "src": "cinematic.jpg",
          "alt": "A hand-drawn scene of two men beside a refrigerator",
          "caption": "Cinematic: Einstein's Inventions"
        },
        {
          "src": "pixel_story.jpg",
          "alt": "A pixel-art castle gate with a wooden horse outside",
          "caption": "Pixel story: The Wooden Horse"
        },
        {
          "src": "shadow_puppet.jpg",
          "alt": "A black spider on a web against an orange glowing screen",
          "caption": "Shadow puppet: Anansi and the Pot of Wisdom"
        }
      ],
      "notes": "All three are example stories in the repository. Open the studio to play them."
    },
    {
      "type": "image",
      "title": "A story book is played, not just watched",
      "image": "story_book.jpg",
      "alt": "A 3D zoo trail with a small child walking toward a safari gate and a panel naming the next stop",
      "caption": "Walk in the Zoo with Baby ZooYan",
      "items": [
        "Walk from stop to stop",
        "Tap things to hear about them",
        "Take a quiz"
      ],
      "notes": "A story book is one web page that the reader steers."
    },
    {
      "type": "chart",
      "title": "Cinematic films and story books lead the examples",
      "chart": "bar",
      "horizontal": true,
      "labels": [
        "Cinematic",
        "Story book",
        "3D film",
        "Pixel story",
        "Shadow puppet",
        "Whiteboard",
        "Life story",
        "Map story",
        "Trailer",
        "Tech timeline",
        "Presentation"
      ],
      "series": [
        {
          "name": "Example stories",
          "values": [
            9,
            6,
            2,
            2,
            2,
            2,
            1,
            1,
            1,
            1,
            1
          ]
        }
      ],
      "source": "28 example stories in stories/, not counting this deck",
      "notes": "Claymation has a sample video in showcase/ and no story folder, so it is not counted here."
    },
    {
      "type": "quote",
      "title": "One line was enough to start an example film",
      "text": "create story on einstein inventions - all of them",
      "by": "The request behind Einstein's Inventions",
      "where": "As recorded in README.md",
      "notes": "The film it led to runs 1 minute 43 seconds. Its facts were written by the assistant and have not been checked by a historian."
    },
    {
      "type": "code",
      "title": "Underneath, a film's words are a short file you can read",
      "language": "story.json",
      "code": [
        "{",
        "  \"title\": \"Pip and the Cookie Shop\",",
        "  \"voices\": {\"narrator\": {\"engine\": \"flite\", \"voice\": \"rms\"}},",
        "  \"music\": {\"engine\": \"synth\", \"style\": \"music_box\"},",
        "  \"lines\": [",
        "    {\"id\": \"n1\", \"voice\": \"narrator\",",
        "     \"text\": \"At the edge of a quiet little town...\"}",
        "  ]",
        "}"
      ],
      "caption": "Shortened from the example in README.md. The pictures are in a second file, scene.py.",
      "notes": "Nobody has to read or edit these: the chat does it. They are there for people who want to."
    },
    {
      "type": "bullets",
      "title": "A story can be in your language and ready to post",
      "items": [
        {
          "text": "27 languages",
          "detail": "Lines, captions and titles are written in it."
        },
        {
          "text": "A voice library",
          "detail": "Keep voices and your own recordings."
        },
        {
          "text": "A choice of AI agent",
          "detail": "Claude Code, or one you switch on."
        },
        {
          "text": "Posts",
          "detail": "Text for YouTube and LinkedIn."
        }
      ],
      "source": "docs/usage.md",
      "notes": "Two of the examples, the Bhagavad Gita and the Ramayana, are narrated in Hindi. A voice for another language is downloaded when you press Get."
    },
    {
      "type": "columns",
      "title": "Rendering happens on your computer, but some things leave it",
      "left": {
        "heading": "Done on this computer",
        "items": [
          "Rendering",
          "Piper and Flite voices",
          "The built-in music",
          "The studio, which only this machine can reach"
        ]
      },
      "right": {
        "heading": "Sent elsewhere",
        "items": [
          "Chat requests, to the AI agent's maker (Anthropic to start with)",
          "Dictation, to the browser's speech service",
          "ElevenLabs lines, if you choose it",
          "Web lookups you ask for"
        ]
      },
      "source": "README.md, docs/usage.md and docs/characters.md",
      "notes": "Some pages also download a 3D viewer or tracking library from the internet when used."
    },
    {
      "type": "bullets",
      "title": "Four things need to be on the machine",
      "items": [
        {
          "text": "Blender 4.2 or newer",
          "detail": "For the 3D films."
        },
        {
          "text": "Claude Code, signed in",
          "detail": "It does the work behind the chat."
        },
        {
          "text": "uv",
          "detail": "Installs the natural voice engine during setup."
        },
        {
          "text": "Python 3.9 or newer",
          "detail": "Chrome or Edge is best for the studio."
        }
      ],
      "source": "README.md and docs/usage.md",
      "notes": "This is version 0.1, tested on Linux."
    },
    {
      "type": "closing",
      "title": "Try it with one story of your own",
      "items": [
        "`uv run storyforge setup`",
        "`uv run storyforge studio`",
        "Press Add story"
      ],
      "cta": "Say what happens, in your own words",
      "text": "The studio opens at http://127.0.0.1:8765",
      "notes": "Ask them for a one-sentence idea now."
    }
  ],
  "transition": "fade",
  "minutes": 8,
  "autoplay": {
    "seconds": 6
  },
  "music": {
    "file": "music_calm.mp3",
    "volume": 0.22
  }
};
