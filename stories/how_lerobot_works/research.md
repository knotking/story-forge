# Research: How LeRobot Works

A Cinema story (`.claude/skills/cinema-skill`): ten Blender shots with narration, about Hugging Face's open-source robot learning library LeRobot.
Every fact was read on **11 December 2026** from LeRobot's own pages (the GitHub repository and huggingface.co/docs/lerobot) and the papers of the
policies named. Nothing is from memory. The library changes quickly: the docs are the authority, not this film.

How the pages were read: the README, `pyproject.toml` and `LICENSE` were downloaded as raw files and searched directly. The documentation pages,
the releases page, the blog post and the arXiv abstracts were read through a fetch tool that returns the page as text and, for some pages, a
summary written by a small model; where only a summary was seen it says so below.

## Sources (all checked 11 December 2026)

| # | Page | URL |
|---|---|---|
| S1 | LeRobot README (raw file, `main`) | https://raw.githubusercontent.com/huggingface/lerobot/main/README.md (repository: https://github.com/huggingface/lerobot) |
| S2 | `pyproject.toml` and `LICENSE` (raw files, `main`) | https://raw.githubusercontent.com/huggingface/lerobot/main/pyproject.toml , .../main/LICENSE |
| S3 | Docs: index ("How It Works", "Get Started") | https://huggingface.co/docs/lerobot/index |
| S4 | Docs: LeRobotDataset v3.0 | https://huggingface.co/docs/lerobot/lerobot-dataset-v3 |
| S5 | Docs: Imitation Learning on Real-World Robots | https://huggingface.co/docs/lerobot/il_robots |
| S6 | Docs: ACT | https://huggingface.co/docs/lerobot/act |
| S7 | Docs: SmolVLA | https://huggingface.co/docs/lerobot/smolvla |
| S8 | Docs: SO-101 | https://huggingface.co/docs/lerobot/so101 |
| S9 | Docs: Compute HW Guide | https://huggingface.co/docs/lerobot/hardware_guide |
| S10 | Releases (summary only) | https://github.com/huggingface/lerobot/releases |
| S11 | Blog: "LeRobot Community Datasets: The 'ImageNet' of Robotics - When and How?" (11 May 2025; summary only) | https://huggingface.co/blog/lerobot-datasets |
| P1 | Zhao, Kumar, Levine, Finn, "Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware" (2023): ACT | https://arxiv.org/abs/2304.13705 |
| P2 | Chi et al., "Diffusion Policy: Visuomotor Policy Learning via Action Diffusion" (2023) | https://arxiv.org/abs/2303.04137 |
| P3 | Shukor et al., "SmolVLA: A Vision-Language-Action Model for Affordable and Efficient Robotics" (2025) | https://arxiv.org/abs/2506.01844 |
| P4 | Black et al., "π0: A Vision-Language-Action Flow Model for General Robot Control" (2024) | https://arxiv.org/abs/2410.24164 |

## What is said or shown, shot by shot

| Shot | Said or shown | Source, in its words |
|---|---|---|
| title | "the open source robot learning library from Hugging Face"; a robot learns a task by being shown it | S1: "LeRobot aims to provide models, datasets, and tools for real-world robotics in PyTorch." S3: "Train - a policy ... learns to imitate your demonstrations." |
| idea | A Python library, built on PyTorch | S1 (above); S3: "a hardware-agnostic, Python-native interface for controlling real robots"; S2: `torch>=2.7` is a dependency |
| idea | Three things: control of real robots, one shared data format, policies ready to train | S3: interface for controlling real robots; "Every dataset uses the standardized LeRobotDataset format"; "LeRobot implements state-of-the-art policies ... all trainable, shareable, and deployable with the same handful of CLI commands" |
| idea, limits | Licence: Apache-2.0 | S2: `license = { text = "Apache-2.0" }`, and the LICENSE file is the Apache License; S1 carries the Apache 2.0 badge |
| teleop | Demonstration by teleoperation: a leader arm moved by hand, a follower arm copying it, a camera | S5: "you'll use a 'teleoperation' device, such as a leader arm or keyboard to teleoperate the robot and record its motion trajectories"; its example loop is `action = teleop_device.get_action(); robot.send_action(action)`; S3: "control the robot yourself (with a leader arm, keyboard, or phone)" |
| teleop | "A follower arm copies every joint" | S8: calibration makes "the leader and follower arms have the same position values when they are in the same physical position". "Every joint" is our plain wording for that |
| teleop | On screen: "A generic arm is shown. The flagship arm in LeRobot's docs is the SO-101." | S8: "our flagship robot, the SO-101"; S3: "SO-101 - our flagship, low-cost arm"; S1 lists SO101 first under supported hardware |
| record | On screen: `lerobot-record` | S1, S4, S5: the command, spelled this way |
| record | "Many times each second": camera frames, joint positions, the action sent | S3: "each demonstration is saved as a dataset: synchronized camera video plus the actions you took"; S4: "Tabular data: ... (states, actions, timestamps)"; every example in S4 and S5 uses `fps: 30` (the film says "many", not a number) |
| record | Row names `observation.images.top`, `observation.state`, `action` | S5: "The camera names you choose (here wrist and top) become the dataset keys observation.images.wrist and observation.images.top"; S4 example: `observation.state`, `action`. S4 warns that feature names depend on the dataset |
| record | Six bars in each cluster | S8: "The follower arm uses 6x STS3215 motors." The film's arm also has six joints; the bars are its own keyed pose (see below) |
| record | An episode; "The tutorial suggests starting with at least fifty" | S5: "We suggest recording at least 50 episodes, with 10 episodes per location."; `--dataset.num_episodes` in the record command |
| dataset | "LeRobotDataset v3.0" | S4: title and first line, "`LeRobotDataset v3.0` is a standardized format for robot learning data"; "included in `lerobot >= 0.4.0`" |
| dataset | Parquet for numbers, MP4 for camera frames, metadata that records where each episode starts and ends; many episodes in one file | S4: "Tabular data ... stored in Apache Parquet"; "Visual data: Camera frames concatenated and encoded into MP4 ... videos are sharded per camera"; "Metadata: ... episode segmentation (start/end offsets into shared Parquet/MP4 files)"; "Many episodes per Parquet/MP4 file" |
| dataset | The layout on the drawers: `meta/` (info.json, stats.json, tasks.parquet, episodes/), `data/`, `videos/` | S4, "Directory layout (simplified)": `meta/info.json`, `meta/stats.json`, `meta/tasks.parquet`, `meta/episodes/`, `data/`, `videos/` (and an optional `scores/`, not shown) |
| dataset | Lives on the Hugging Face Hub; others can load it or stream it | S1: "hosted on the Hugging Face Hub, enabling efficient storage, streaming and visualization"; S4: `LeRobotDataset(repo_id)` and `StreamingLeRobotDataset` |
| policy | The policy is the neural network that controls the robot | S3: "a policy (the neural network that will control the robot)" |
| policy | Images and joint positions in, a chunk of future actions out | S6 (ACT): takes "Multiple RGB images", "Current robot joint positions" and "outputs a chunk of k future action sequences"; S7 (SmolVLA): camera views, sensorimotor state and "a natural language instruction ... when generating an action chunk" |
| policy | Families: ACT and Diffusion (imitation learning); SmolVLA and Pi0 (vision-language-action) | S1 table: "Imitation Learning: ACT, Diffusion, VQ-BeT, Multitask DiT Policy"; "VLAs Models: Pi0, Pi0Fast, Pi0.5, ... SmolVLA, ..."; S9 lists `act`, `diffusion`, `smolvla`, `pi0`. Papers P1 to P4 |
| policy | ACT is "the one the docs recommend first" | S6: "the first model we recommend when you're starting out"; S3: "Start with ACT, our recommended first policy" |
| policy | VLA models "also take an instruction in words"; on screen “Grab the black cube” | S7 (above); P4: π0 is built on a vision-language model. The sentence is the docs' own example task, `--dataset.single_task="Grab the black cube"` (S4, S5) |
| train | On screen: `lerobot-train` | S1, S5, S6 |
| train | "Training is imitation" | S5: "you'll train a neural network to imitate these trajectories" |
| train | "a small policy like ACT can train in a few hours, on one graphics card" | S6: "Trains in a few hours on a single GPU"; S5: "Training should take several hours" |
| eval | The trained policy runs the robot alone; you run it several times and count | S3: "Deploy - run the trained policy on the robot and watch it complete the task on its own"; S5: evaluation with `lerobot-rollout`, including an `episodic` strategy; S1: `--eval.n_episodes=10` in the simulation example. "Count how often it works" is our description of evaluating over episodes |
| eval | "Nothing is guaranteed. The result depends on your data, and your setup." | Our summary of S7 ("the data quality and quantity is definitely a key"; fine-tuning "required for optimal performance in your setup") and S5's data tips. No success rate is given anywhere in the film |
| loop | Record, train, evaluate, share; datasets and policies go back to the Hub | S3's own wording is "Teleoperate → Record → Train → Deploy"; the film's four words are ours. S5: the dataset "is pushed to your Hugging Face page after recording"; `--policy.repo_id` pushes the model; S1: "shared datasets and pretrained models" |
| loop | No robot: train on shared datasets, evaluate in simulation (LIBERO, Meta-World) | S3, "No hardware yet": "train on an existing LeRobot dataset from the Hub", "evaluate in simulation, against benchmarks like LIBERO or Meta-World"; S1: "`lerobot-eval` ... standard benchmarks like LIBERO, MetaWorld" |
| limits | "With too few demonstrations, it performs badly" | S7: "We tried similar dataset with 25 episodes, and it was not enough leading to a bad performance." (one case, SmolVLA on one task) |
| limits | "keep the cameras fixed, and add variety slowly" | S5: "Keep the cameras fixed and maintain consistent grasping behavior"; "Avoid adding too much variation too quickly, as it may hinder your results." |
| limits | "Even a pre-trained model, like SmolVLA, needs fine tuning on your own data" | S7: "SmolVLA is a base model, so fine-tuning on your own data is required for optimal performance in your setup." |
| limits | "Teaching robots to handle new scenes is still a data problem. That is why the data is shared." | S11 (summary only) frames generalisation as a matter of data and its diversity; S1: the goal is that "everyone can contribute to and benefit from shared datasets and pretrained models". This is the softest line in the film: see below |

## Commands shown

Two, by name only, exactly as the docs spell them: `lerobot-record` and `lerobot-train`. (The docs also have `lerobot-teleoperate`, `lerobot-rollout`
for a real robot, `lerobot-eval` for simulation, `lerobot-replay`, `lerobot-calibrate` and others; none is shown.)

## Version

- The dataset format is "LeRobotDataset v3.0" (S4).
- `pyproject.toml` on `main` says `version = "0.7.2"` (S2). The releases page, read as a summary, gave v0.7.1 on 10 December as the latest release,
  without a year on the page. No version number is said or shown in the film other than the dataset format's.

## Not made up, and how

- The bars in the record and policy shots are the film's own arm: six values (pan, shoulder, elbow, wrist, wrist roll, gripper) read back from the
  pose that was keyed at that moment, scaled to fixed ranges. The white row is the pose, the amber row is the pose 0.13 s later (the action the
  arm is about to follow). They are a picture of what is recorded, not data from a real robot.
- The little camera frames are drawn from the same pose: the block and the gripper where the arm has them, seen from above.
- The error curve in the train shot is a formula chosen for its shape (a falling exponential with a small ripple). It has no numbers on its axes
  and carries the words "SCHEMATIC CURVE · NOT MEASURED DATA".
- The row of four ticks and one cross in the evaluation shot is an illustration and says so on screen. It is not a success rate.
- "episode 0, episode 1, episode 2" on the drawers shows that several episodes share one file; the lengths drawn are arbitrary.

## Could not confirm, softened or dropped

- **Sim-to-real**: nothing read on a primary page says anything about it, so it is not in the film.
- **Failing when the scene, light or camera changes**: the docs give advice (fixed cameras, consistent lighting, variety added slowly) but the pages
  read do not state that a policy fails in a new scene. The film therefore quotes the advice and says only that new scenes are "still a data
  problem", which rests on the blog post S11 read as a summary, not on its full text. Treat that closing line as our reading, not a quotation.
- **The Diffusion policy's own docs page** could not be opened (one address answered that the page is not in the current version, the other 404).
  Diffusion is named as type only, on the strength of the README table (S1) and the hardware guide (S9); the film says nothing about how it works.
- **π0**: named as "Pi0", the README's spelling. Its LeRobot docs page was not read; that it takes a language instruction rests on its paper (P4).
- **"A chunk of future actions"** is documented for ACT and SmolVLA (S6, S7). The film says it of "the policy" in general; other policy types in
  the library (for example the reinforcement-learning ones) were not checked and are not named.
- **"Many times each second"**: the docs' examples record at 30 frames a second; the film gives no number because the rate is a setting.
- **The release date and number** (S10) were seen only as a summary; nothing in the film depends on them.
- The supported-hardware list is long and changes (S1: "SO101, OpenARM, LeKiwi, Unitree G1, reBot B601, Koch, HopeJR, OMX, EarthRover, Gamepads,
  Keyboards, Phones and more"). Only the SO-101 is named, and only on screen.
- No benchmark, success rate, parameter count or training cost is given, apart from "a few hours on one GPU" for ACT, which is the docs' phrase.

## How names are spelled for the voice (guesses nobody has heard)

The narrator is Piper `en_US-ryan-medium` at stretch 1.3. `cinema/shots.json` spells some names by sound; the words on screen are spelled properly.

| Meant | Written for the voice |
|---|---|
| LeRobot | "Luh Robot" |
| PyTorch | "Pie Torch" |
| ACT | "Act" |
| SmolVLA | "Smoll V L A" |
| π0 / Pi0 | "Pie Zero" |
| MP4 | "M P four" |
| Apache-2.0 | "Apache two point oh" |
| teleoperation | "tele-operation" |
| fine-tuning, pretrained | "fine tuning", "pre-trained" |

"Parquet", "Hugging Face Hub" and "Diffusion" are left as they are. Nobody has listened to the result: the audio cannot be heard from the command line.

## How it was made, and what differs from the skill's default route

- No Higgsfield image tool was used and no reference frame was generated: the look was settled on test stills.
- The skill's shots are silent 4 to 8 second clips; here ten shots are timed to a narrator, 13 to 27 seconds each, with quiet synthesised music.
- The kit (`room`, `text`, `row`, `line`, `plate`, `camera`, `fade`, `heat`, `pop`, the compositor finish, the IN FRAME check) is copied from
  `stories/the_history_of_prime_numbers/cinema/scene.py`. Changed in this copy: boxes carry their size in the mesh so bevels are even; the pool of
  light behind the set is drawn from object coordinates (in the original it comes out black) and is turned well down; the haze volume is off,
  because it cost about a second a frame at 1080p; 40 samples and the denoiser's fast setting.
- New here: the jointed arm (`Arm`: pan, shoulder, elbow, wrist, wrist roll, gripper as parented empties, posed by where the gripper should be),
  `pick_place`, `carry` (the block), `tripod`, `bars`, `card`, `label`, `arrow`, `net`.
- The arm is generic and carries no logo. The hand that moves the leader arm is only a dark shape on a forearm that leaves the frame: the skill
  says never to model a hand, so it is kept in shadow.
- Meant to be rendered at 1920 x 1080 (`--k 2`), not the skill's 3840 x 2160.
