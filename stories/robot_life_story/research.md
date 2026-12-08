# The life of a robot: research

Gathered on 8 December 2026. The film may say or show only what is in the "Usable" lists. Each item gives its
source. "Checked" means a search on 8 December 2026 returned the source and the fact; "standard reference" means it
is general, long-established engineering knowledge or the document's own printed title, author and year, not
re-opened today. Company facts are as of 8 December 2026 and the film must say so.

## Usable: build (the body)

1. A robot's body is a set of rigid links joined by motors (actuators); sensors tell it where its joints are
   (encoders), which way is up and how it is moving (an inertial unit), and what is around it (cameras); a computer
   on board runs the controller many times a second. (Standard reference.)
2. Bodies have become cheap enough to buy or print:
   - LEAP Hand (Carnegie Mellon, 2023): a robot hand with 16 motors that costs less than $2,000 and can be assembled
     in under four hours with a 3D printer and a screwdriver; about one eighth the cost of the Allegro Hand it was
     compared with. (Checked: cs.cmu.edu news, 2023; RSS 2023 paper.)
   - SO-101 arm (Hugging Face, April 2025, successor to the SO-100): 3D-printable, from about $100 in parts; kits
     and assembled units cost $100 to about $500 depending on the supplier. (Checked: TechCrunch, 28 April 2025.)
   - Unitree Go2 robot dog: from $1,600. Boston Dynamics Spot: $74,500 when sales opened to US businesses on
     16 June 2020. (Checked: TechCrunch 16 June 2020; Interesting Engineering, CES 2025.)
   - Unitree G1 humanoid: list price $16,000 when unveiled in May 2024; Unitree's own page now says "from $13.5K".
     Unitree H1: $90,000 base. (Checked: The Robot Report, 15 May 2024; unitree.com/g1. Resellers' prices vary.)

## Usable: train (two ways a robot learns)

3. Trial and error in simulation (reinforcement learning): the robot tries, gets a score (a reward), and a neural
   network, the "policy", is adjusted to score higher. It needs far more tries than a real machine could survive, so
   it is done in a physics simulator, with thousands of copies of the robot at once. (Standard reference.)
4. "Learning to Walk in Minutes" (Rudin, Hoeller, Reist, Hutter; ETH Zurich and NVIDIA, 2021): thousands of
   simulated ANYmal robot dogs in parallel on one graphics card (NVIDIA Isaac Gym); a walking policy for flat ground
   in under four minutes, and for rough terrain in twenty minutes; then run on the real robot. (Checked: arXiv
   2109.11978; PMLR 164.)
5. Copying people (imitation learning): a person steers the robot through a task (teleoperation), the recordings
   become training data, and the policy learns to produce the same motions from camera pictures. ALOHA (Zhao and
   others, 2023): a two-armed teleoperation rig built from off-the-shelf parts for under $20,000, with a method
   called ACT (action chunking with transformers). (Checked: arXiv 2304.13705.)
6. Pooling data: Open X-Embodiment (October 2023): more than one million recorded robot trajectories from 22 kinds
   of robot, gathered by 21 institutions; a model trained on the pooled data did about 50% better on average than
   the same model trained on one robot's data alone. (Checked: arXiv 2310.08864. Google DeepMind's own post says
   33 labs: use the paper's "21 institutions".)
7. Models that take pictures and words and give motions ("vision-language-action" models): pi-zero from Physical
   Intelligence (31 October 2024), shown folding laundry; NVIDIA's Isaac GR00T N1 (March 2025), an open model for
   humanoid robots. (Checked: pi.website/blog/pi0; arXiv 2410.24164; arXiv 2503.14734.)

## Usable: sim to real

8. The gap: a simulator is never exactly the world. Friction, motor delays, sensor noise, the weight of a cable are
   all a little wrong, so a policy that is perfect in simulation can fail on the real machine. (Standard reference.)
9. Domain randomization: do not make the simulation perfect; make it varied. Change friction, masses, delays,
   lighting and colours on every try, so the real world looks like just one more variation. (Checked: OpenAI
   "Learning Dexterity"; the idea's first paper, Tobin and others 2017, is a standard reference.)
10. HANDS. OpenAI's Dactyl (2018): a Shadow Dexterous Hand learned to turn a block in its fingers, trained entirely
    in simulation with about a hundred years of simulated experience gathered in about 50 hours. (Checked: OpenAI;
    IEEE Spectrum.) In October 2019 the same hand solved a Rubik's Cube one-handed using automatic domain
    randomization, which makes the simulation harder as the policy improves. It succeeded 60% of the time on
    scrambles needing 15 turns, and 20% on the hardest, needing 26. (Checked: openai.com "Solving Rubik's Cube".)
    The cube figures must be given with their conditions, never as a bare "60%".
11. DOGS. ANYmal at ETH Zurich. 2019 (Hwangbo and others, Science Robotics): the team measured the real motors and
    trained a small neural network, an "actuator net", to imitate them, and put it inside the simulator for each of
    the 12 joints; the policy trained there ran on the real robot. 2020 (Lee and others, Science Robotics): a
    controller trained only in simulation, using only the robot's sense of its own joints and body, walked outdoors
    over mud and snow it had never met in training. (Checked: arXiv 1901.08652; arXiv 2010.11251.)
12. HUMANOIDS. The same recipe (reinforcement learning in simulation, randomization, then the real machine) is now
    used for two-legged robots; small humanoids such as the Unitree G1 are sold to laboratories as platforms for it.
    (Checked that the G1 is sold as a platform; the general statement is a standard reference. Name no specific
    humanoid result that is not in this file.)

## Usable: LeRobot

13. LeRobot is Hugging Face's open-source robotics library, unveiled in May 2024. It was started by Remi Cadene,
    who joined Hugging Face in March 2024 from Tesla. He described it as "to robotics what the Transformers library
    is to NLP" (natural language processing). It gives shared data formats, tools to record and view demonstrations,
    and ready-made learning methods. (Checked: VentureBeat; InfoQ, May 2024.)
14. Its usual loop: build or buy a low-cost arm (the SO-101: one "leader" arm a person moves, one "follower" that
    copies it), record a few dozen demonstrations, train a policy, run it on the arm, share the dataset.
    (Checked for the arm and library: TechCrunch 2025. "A few dozen" is typical guidance, not a measured figure:
    say "a set of demonstrations", no number.)
15. Hardware around it: Hugging Face acquired Pollen Robotics in 2025; Reachy Mini, a small desktop robot, is $399
    (lite) or $499 (wireless) on Hugging Face's own page. (Checked: huggingface.co/blog/reachy-mini. Earlier press
    gave $299 and $449: use the company's page.) A "LeRobot Open Humanoid v0.1" kit at $2,500 was reported on
    10 June 2026. (Checked in one secondary source only: optional, and say "reported".)
16. Releases in 2026: version 0.6 on 7 July 2026 and version 0.7 on 5 November 2026; 0.7 lets the policy run on a
    remote machine with a graphics card while a small computer beside the robot handles cameras and motors.
    Hugging Face says its hub now holds almost 300 terabytes of open robot data in LeRobot format. (Checked:
    secondary coverage of the release notes, November 2026. Say "Hugging Face says" for the 300 terabytes.)

## Usable: deployment

17. Robot dogs went to work first: Boston Dynamics has sold Spot commercially since June 2020 (item 2); ANYmal is
    sold by ANYbotics for industrial inspection. (Spot: checked. ANYbotics inspection: standard reference, not
    re-checked today: one cautious clause at most.)
18. Humanoids, as of 2026, are in pilots and first paid industrial work, mostly moving totes and parts:
    - Agility Robotics' Digit works at a GXO logistics site under a robots-as-a-service contract and is reported to
      have moved more than 100,000 totes there.
    - Figure's humanoid ran a ten-month trial at BMW's plant in Spartanburg.
    - Apptronik's Apollo is reported to be working with Mercedes-Benz.
    - Boston Dynamics' electric Atlas is committed to Hyundai's factories.
    (Checked, but from industry reports and blogs, 2026: say "reported". Give NO unit counts for any company:
    the counts found disagree with each other.)
19. Tesla's Optimus: sources disagree about whether it is in production or in internal use only. Either leave Tesla
    out or say only that it is developing a humanoid called Optimus. (Checked: conflicting reports.)

## Usable: companies (name in plain text only, no logos)

Bodies: Boston Dynamics (Spot, Atlas), Unitree (Go2, G1, H1), ANYbotics (ANYmal), Agility Robotics (Digit),
Figure, Apptronik (Apollo), Shadow Robot (the Shadow Dexterous Hand), Tesla (Optimus, see item 19).
Brains and tools: NVIDIA (Isaac simulators, GR00T), Hugging Face (LeRobot), Physical Intelligence (pi-zero),
Google DeepMind (Open X-Embodiment, with partner laboratories), OpenAI (the 2018 and 2019 hand results).
Universities named above: ETH Zurich, Carnegie Mellon.

## Usable: open challenges

20. Data: language models learned from the text of the internet; there is no internet of robot motion. The largest
    open collections are on the order of a million trajectories (item 6) and hundreds of terabytes (item 16), and
    every hour has to be recorded on a robot or made in simulation. (Items 6 and 16; the comparison is a standard
    observation in the field.)
21. Hands: walking transferred from simulation sooner than handling things did. Contact with objects, soft things
    like cloth, and the sense of touch are hard to simulate; even the 2019 cube result worked only part of the time
    (item 10). (Item 10; standard reference.) An ICRA 2026 competition is about handling garments at home.
    (Checked: ICRA 2026 competitions page.)
22. Reliability: a demonstration that works most of the time is not a product. A CoRL 2026 workshop describes
    turning laboratory demonstrations into systems "reliable enough to be trusted" across users, tasks and settings
    as an open challenge. (Checked: hc-robot-learning.github.io.) Give no reliability percentage.
23. The remaining gap: randomization covers what the designers thought to vary; the real world keeps adding cases
    they did not. (Standard reference.)
24. Safety around people, battery life and cost are the practical limits on where robots can work. (Standard
    reference: say it in one general sentence, with no figures and no standard numbers.)

## Arithmetic

- "About a hundred years in about 50 hours" (item 10) is as reported; do not compute a speed-up factor.
- $74,500 / $1,600 = 46.6: "a robot dog for about a forty-sixth of the price" may be said only with both products
  and both dates named (Spot 2020, Go2 from $1,600), since they are different machines; safer to show the two
  prices side by side and say nothing more.

## Uncertain, disputed or left out

- How many humanoids are deployed, by any company; Unitree's shipment figures; Hyundai's planned Atlas numbers:
  sources conflict. Left out.
- Any claim about which company is "ahead". Left out.
- The Shadow Hand's joint count, Diffusion Policy, 1X, Sanctuary, Skild and other companies and methods not listed
  above: not checked today. Left out.
- Whether Lee and others (2020) used a "teacher and student" training scheme: not confirmed in today's results.
  Do not describe the scheme; item 11's wording is enough.
- No real person is drawn. Researchers are named only in plain captions with their paper, and Remi Cadene only by
  name and the one quotation in item 13. No company logos or product likenesses copied from photographs: the hand,
  dog, arm and humanoid are original drawings of the general type.

## Sources

- LEAP Hand: https://www.cs.cmu.edu/news/2023/leap-hand ; https://arxiv.org/abs/2309.06440v1
- SO-101: https://techcrunch.com/2025/04/28/hugging-face-releases-a-3d-printed-robotic-arm-starting-at-100
- Spot: https://techcrunch.com/2020/06/16/now-any-us-business-can-buy-boston-dynamics-spot-robot-for-74500
- Go2 price: https://interestingengineering.com/ces-2025/unitree-shows-off-affordable-humanoid-dog-robots
- Unitree G1: https://www.therobotreport.com/unitree-robotics-unveils-g1-humanoid-for-16k/ ; https://www.unitree.com/g1
- Learning to Walk in Minutes: https://arxiv.org/abs/2109.11978 ; https://proceedings.mlr.press/v164/rudin22a.html
- ALOHA and ACT: https://arxiv.org/pdf/2304.13705.pdf
- Open X-Embodiment: https://arxiv.org/pdf/2310.08864 ; https://deepmind.google/blog/scaling-up-learning-across-many-different-robot-types/
- pi-zero: https://www.pi.website/blog/pi0 ; https://arxiv.org/pdf/2410.24164
- GR00T N1: https://arxiv.org/html/2503.14734v2
- Dactyl: https://openai.com/index/learning-dexterity ; https://spectrum.ieee.org/openai-demonstrates-complex-manipulation-transfer-from-simulation-to-real-world
- Rubik's Cube: https://openai.com/index/solving-rubiks-cube ; https://arxiv.org/pdf/1910.07113.pdf
- ANYmal 2019: https://arxiv.org/abs/1901.08652 ; ANYmal 2020: https://arxiv.org/pdf/2010.11251
- LeRobot launch: https://venturebeat.com/automation/hugging-face-launches-lerobot-open-source-robotics-code-library/ ; https://www.infoq.com/news/2024/05/lerobot-huggingface-robotics
- Reachy Mini: https://huggingface.co/blog/reachy-mini
- LeRobot 0.7: https://www.roboticsfieldguide.com/news/2026-11-05-lerobot-0-7-0/ ; https://www.seeedstudio.com/blog/2026/11/25/lerobot-v070-update-robot-learning-rebot-b601-rs-support/
- LeRobot 0.6: https://roboskin.ai/news/lerobot-v060-world-models-vla-evaluation-2026
- LeRobot Open Humanoid (reported): https://freeainews.com/open-source/hugging-face-3d-printed-humanoid-open-source/
- Humanoid deployments (industry reports, 2026): https://kraneshares.com/humanoid-robotics-in-2026-the-race-from-pilot-to-platform/ ;
  https://www.idc.com/resource-center/blog/humanoid-robotics-commercialization-2026/ ;
  https://algorithmine.com/research/humanoid-robots-warehouse-deployment-2026 ; https://codeoxi.com/blog/humanoid-robots-deployed
- Open challenges: https://hc-robot-learning.github.io/ ; https://2026.ieee-icra.org/program/competitions/

## What the film says

Each narration line of `film/script.json` (by its id) and the item it rests on. "Hero" means the film's invented robot: those
lines are the story, not facts. What is shown on screen without being spoken is listed after the lines.

| Line | Narration | Rests on |
|---|---|---|
| c1 to c4 | A robot takes its first step on real ground. And it stumbles. It walked perfectly a thousand times before this. Just never here. | Hero (the stumble illustrates item 8; "a thousand times" is the story's own figure) |
| b1 | A robot's life starts as parts on a bench. | Hero |
| b2 | Its body is a set of rigid links, joined by motors called actuators. | Item 1 |
| b3 | Sensors tell it where its joints are, which way is up, and what is around it. | Item 1 |
| b4 | An on-board computer runs the controller, many times a second. | Item 1 |
| b5 | Bodies have become cheap enough to buy or print. | Item 2 |
| b6 | A hand with 16 motors, the LEAP Hand: under $2,000. | Item 2, LEAP Hand |
| b7 | An arm, the SO-101: from about $100 in parts. | Item 2, SO-101 |
| b8 | A dog, the Unitree Go2: from $1,600. | Item 2, Go2 |
| b9 | A humanoid, the Unitree G1: $16,000 when unveiled in 2024. | Item 2, G1 |
| t2 | One way is trial and error: reinforcement learning. | Item 3 |
| t3 | The robot tries, and gets a score, called the reward. | Item 3 |
| t4 | A neural network, the policy, picks each motion, and is adjusted to score higher. | Item 3 |
| t5 | That takes more tries than a real machine could survive, so it happens in simulation: thousands of copies in a physics world inside a computer. | Item 3 |
| t6 | In 2021, thousands of simulated ANYmal robot dogs learned to walk on flat ground in under 4 minutes, on one graphics card. | Item 4 |
| t7 | The other way is copying people: imitation learning. | Item 5 |
| t8 | A person steers the robot through a task, called teleoperation, and the policy learns from the recordings. | Item 5 |
| t9 | In 2023, laboratories pooled more than 1 million recordings from 22 kinds of robot. | Item 6 |
| t10 | Some models now take pictures and words, and give motions: pi-zero from Physical Intelligence, and GR00T N1 from NVIDIA. | Item 7 |
| s1 | But a simulator is never exactly the world. | Item 8 |
| s2 | Friction, motor delays, sensor noise: all a little wrong. | Item 8 |
| s3 | A policy that is perfect in simulation can fail on the real machine: the sim-to-real gap. | Item 8 |
| s4 | The fix is domain randomization: do not make the simulation perfect; make it varied. | Item 9 |
| s5 | Change friction, masses, delays and lighting on every try, and the real world looks like one more variation. | Item 9 |
| h1 | Hands: in 2018, OpenAI's Dactyl turned a block in a robot hand, trained only in simulation. | Item 10 |
| h3 | In 2019 it solved a Rubik's Cube: 60% of the time on scrambles needing 15 turns, 20% on the hardest, needing 26. | Item 10, with its conditions |
| d1 | Dogs: in 2019, the ANYmal team measured the real motors, and taught a small network to imitate them inside the simulator. | Item 11 (2019) |
| d2 | In 2020, a controller trained only in simulation walked over mud and snow it had never met. | Item 11 (2020) |
| u1 | Humanoids: the same recipe is now used for two-legged robots. | Item 12 |
| r1 to r3 | So why did our robot stumble? Its simulated floor never changed. Trained again on thousands of different floors, it walks. | Hero, illustrating items 8 and 9 |
| l1 | LeRobot is Hugging Face's open-source robotics library, unveiled in May 2024. | Item 13 |
| l2 | Remi Cadene, who started it, described it as: to robotics what the Transformers library is to NLP. | Item 13 (the one quotation) |
| l3 | Its usual loop: a person moves a leader arm, and a low-cost follower arm copies it. | Item 14 |
| l4 | Record demonstrations, train a policy, run it on the arm, share the dataset. | Item 14 (no number of demonstrations) |
| l5 | Version 0.7, from November 2026, lets the policy run on a remote machine with a graphics card. | Item 16 |
| l6 | Hugging Face says its hub now holds almost 300 terabytes of open robot data. | Item 16 ("Hugging Face says") |
| w1 | Then comes the job. | Hero |
| w2 | Robot dogs went first: Boston Dynamics has sold Spot since June 2020. | Item 17 |
| w3 | Humanoids, as of 2026, are in pilots and first paid work, mostly moving totes and parts. | Item 18 |
| w4 | Agility's Digit is reported to have moved more than 100,000 totes at a GXO logistics site. | Item 18, Agility ("reported") |
| w5 | Figure's humanoid is reported to have run a ten-month trial at a BMW plant. | Item 18, Figure ("reported") |
| w6 | Apptronik, Boston Dynamics and Tesla are each developing humanoids too. | Items 18 and 19 (Tesla: only that it is developing Optimus) |
| o2 | Data: language models learned from the internet's text, but there is no internet of robot motion. | Item 20 |
| o3 | Hands: contact, cloth and touch are hard to simulate. | Item 21 |
| o4 | Reliability: a demonstration that works most of the time is not a product. | Item 22 |
| o5 | The gap: randomization covers only what its designers thought to vary. | Item 23 |
| o6 | And safety around people, battery life and cost limit where robots can work. | Item 24 |
| e1, e2 | Our robot was built, trained, carried across the gap, and put to work. The real world still has more to teach it. | Hero; the last line restates item 23 |

Shown on screen but not spoken:

- Price cards (item 2): "Carnegie Mellon · 2023", "16 motors. Built in under four hours with a 3D printer and a screwdriver."; "Hugging Face ·
  April 2025", "Kits and built arms: $100 to about $500."; "Boston Dynamics Spot, $74,500 in June 2020" (beside the Go2's price, called
  another machine and another year, with no ratio); "Unitree's page now says 'from $13.5K'. Unitree H1: $90,000 base."
- Item 4: the paper's title, authors, ETH Zurich and NVIDIA, 2021; "20 minutes for rough terrain"; "then run on the real robot".
- Item 5: ALOHA, Zhao and others, 2023, a two-armed teleoperation rig built from off-the-shelf parts for under $20,000; its method ACT.
- Item 6: "Open X-Embodiment · October 2023", "21 institutions", "about 50% better, on average, than the same model trained on one robot's
  data alone".
- Item 7: "Physical Intelligence · 31 October 2024 · shown folding laundry"; "NVIDIA · March 2025 · an open model for humanoid robots".
- Item 8: "the weight of a cable". Item 9: "colors".
- Item 10: "a Shadow Dexterous Hand"; "about 100 years of simulated experience, gathered in about 50 hours"; "October 2019", "one-handed";
  "automatic domain randomization: the simulation gets harder as the policy improves".
- Item 11: "ETH Zurich", "Hwangbo and others, Science Robotics", "actuator net", "one for each of the 12 joints", "the policy trained there
  ran on the real robot"; "Lee and others, Science Robotics", "using only the robot's sense of its own joints and body".
- Item 12: "Small humanoids such as the Unitree G1 are sold to laboratories as platforms for it."
- Item 13: "who joined Hugging Face in March 2024, from Tesla"; "shared data formats", "tools to record and view demonstrations",
  "ready-made learning methods"; "NLP: natural language processing".
- Item 14: "the SO-101, from about $100 in parts". Item 15: "Pollen Robotics, acquired by Hugging Face in 2025"; "Reachy Mini: $399 lite,
  $499 wireless, prices on Hugging Face's own page". Item 16: "LeRobot 0.6, 7 July 2026", "LeRobot 0.7, 5 November 2026", "a small
  computer beside the robot: it handles cameras and motors", "in LeRobot format".
- Item 17: "ANYbotics, ANYmal, sold for industrial inspection". Item 18: the board (Agility Robotics' Digit at a GXO logistics site under a
  robots-as-a-service contract; Figure's ten-month trial at BMW's plant in Spartanburg; Apptronik's Apollo reported to be working with
  Mercedes-Benz; Boston Dynamics' electric Atlas committed to Hyundai's factories), headed "as reported in 2026", with a card saying no
  unit counts are given because the published counts disagree. Item 19: "Tesla · Optimus: developing a humanoid called Optimus."
- Item 20: "the largest open collections: about a million trajectories, hundreds of terabytes"; "every hour of it: recorded on a robot,
  or made in simulation". Item 21: "Walking transferred from simulation sooner than handling things did."; "ICRA 2026: a competition on
  handling garments at home." Item 22: "A CoRL 2026 workshop: an open challenge: systems 'reliable enough to be trusted' across users,
  tasks and settings." Item 23: "the real world keeps adding cases they did not."
- The closing card lists the "companies" section as written, and also Pollen Robotics, GXO, BMW, Mercedes-Benz and Hyundai (items 15, 18).

Left out of the film: the reported "LeRobot Open Humanoid v0.1" kit (item 15, one secondary source), NVIDIA Isaac Gym by name, the
"forty-sixth of the price" comparison, every unit count, and everything in "Uncertain, disputed or left out".
