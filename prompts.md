# Prompt log

Every prompt given to an AI tool for this project, in order, word for word.

## 1

- **Date:** 2026-11-24
- **Tool:** Claude Code
- **Prompt:**

  ```
  Create" through "by hand," and paste it into Claude Code: "Create a file in the repo called prompts.md. From now on, every time I give you a prompt, add an entry to it before you act. Number the entries in order. Each entry has the date, the tool, which is Claude Code, my exact prompt word for word, one sentence on what you changed, and the commit message you used. Commit prompts.md along with the code in the same commit, but do not push. Only commit locally. I will tell you when to push, and I will push when I'm ready. Don't summarize or reword my prompts. If I switch to Codex, I'll add those entries by hand
  ```

- **What changed:** Created prompts.md to log every prompt, and added CLAUDE.md so future Claude Code sessions follow the logging rule.
- **Commit message:** Add prompt log and logging rule

## 2

- **Date:** 2026-11-27
- **Tool:** Claude Code
- **Prompt:**

  ```
  I'm recording a 45 second demo video of the new trigger. Write me a short narration script in plain language. Cover what the sensor detects, what the sign does when I walk up and when I walk away, which value or line in the Python code changed, and what to watch for. Use short sentences I can read aloud. No dashes. Coming!
  ```

- **What changed:** Added demo-narration.md, a 45 second read-aloud script for the Fading Light demo.
- **Commit message:** Add 45 second demo narration script

## 3

- **Date:** 2026-11-27
- **Tool:** Claude Code
- **Prompt:**

  ```
  I think we need to go over this script a little bit and what the code is actually doing. So I'm gonna paste in here what I created with Claude Chat. I don't think that it describes everything perfectly, and I think that you understand more how the code actually works. Let me tell you what's happening in the video. In the video, I start standing next to the laptop. Nothing is triggered. No lights turn on. As I get close, I waver my body a little bit over the time of flight sensor. And then the LED lights start sparkling or glitching, if you will. There's no steady stream of color. It's just a glitch because I'm so close to the time of flight sensor. So I start to back away. As I back away, you get a steadier but not so bright stream. The further away I am, the lights give a steady stream of brightness. So now I'm backed away a significant amount from the lights, and then I slowly start to approach them. As I start to approach them, you will see them turn dark or turn off, if you will. And then when I hover over them, they start to glitch. Could you write a script that demonstrates using some of our technology knowledge and our coding knowledge to describe this 46-second video?
  ```

- **What changed:** Rewrote demo-narration.md to follow the video's timeline and explain what the sensor and the Fading Light code are doing at each moment.
- **Commit message:** Rewrite demo narration to match the video and the code

## 4

- **Date:** 2026-11-27
- **Tool:** Claude Code
- **Prompt:**

  ```
  Could you rephrase the term whole frames black out to something that is um, somebody can understand? Everything else looks really good in that script. Just that part is a little hard to understand. just update the script for us.
  ```

- **What changed:** Replaced "Whole frames black out" in demo-narration.md with plainer wording.
- **Commit message:** Use plainer wording for the blackout line in the narration

## 5

- **Date:** 2026-11-27
- **Tool:** Claude Code
- **Prompt:**

  ```
  I don't really like what you said about now I walk back in, the light fades fast. I don't like this part. Coming close is easy to punish, leaving is slow to forgive. Can you get rid of that? The now I walk back in, the light fades fast is fine, but the coming close is easy to punish, leaving is slow to forgive. I would like to delete that, please.
  ```

- **What changed:** Deleted the line "Coming close is easy to punish. Leaving is slow to forgive." from demo-narration.md.
- **Commit message:** Remove the punish and forgive line from the narration

## 6

- **Date:** 2026-11-27
- **Tool:** Claude Code
- **Prompt:**

  ```
  I'd like to update the narration so that we start it with this is T-Lab fading light. Up close, it glitches. The nearer you get, the less light you get. That's the beginning of it. Then we go into the description of the sensor. We don't have to say sensor twice. We can just say something like the Arduino microcontroller is connected to a time of flight sensor. And I'm wondering, and this is a question for you, is it important to say it fires an invisible infrared pulse? Actually, I do think so. Okay, so we'll keep that. So then after we say the thing about the Arduino microcontroller, we say it fires an invisible infrared pulse and times how long it takes to bounce back. That tells the Arduino how far away I am. And then we can say about 25 times a second. And then we go into the next part. We go into, as I back away, the light returns. But it returns slowly. The further I go, the brighter and steadier it is. Past 1 meter, it glows at full strength. Now I walk back toward the sensor. The light fades fast. The steady glow is gone. Pixels drop out. Random colors spark. Sometimes the whole sign blinks off for a split second. I want you to rewrite it in that order.
  ```

- **What changed:** Rewrote demo-narration.md in the new order: title and glitch first, then the sensor, then backing away, then walking back in.
- **Commit message:** Reorder the demo narration

## 7

- **Date:** 2026-11-27
- **Tool:** Claude Code
- **Prompt:**

  ```
  You also don't need to push this, this script to GitHub.
  ```

- **What changed:** Took demo-narration.md out of the unpushed commits and added it to .gitignore, so it stays only on this computer.
- **Commit message:** Keep the demo narration script out of the repository

## 8

- **Date:** 2026-11-27
- **Tool:** Claude Code
- **Prompt:**

  ```
  do you know how i block the original sound of the video on adobe express?
  ```

- **What changed:** No project files changed; answered a question about muting a video's original sound in Adobe Express.
- **Commit message:** Log prompt 8 (Adobe Express audio question)

## 9

- **Date:** 2026-11-27
- **Tool:** Claude Code
- **Prompt:**

  ```
  I think we need to work on the script a little bit more. I would like the beginning to be, this is T-Lab fading light code. Up close, it glitches. The nearer you get, the more it glitches. The Arduino microcontroller is connected to a time-of-flight sensor. The time-of-flight sensor fires an invisible infrared pulse and times how long it takes to bounce back. That tells the Arduino how far away I am, about 25 times a second. As I back away, the light returns slowly. The further I go, the steadier the light is. Now I walk back toward the sensor. The light begins to get brighter. But the closer I get, the light now begins to glitch. Pixels drop out, random colors spark. Sometimes the whole sign blinks off for a split second before it glitches.
  ```

- **What changed:** Rewrote the narration in demo-narration.md (kept on this computer only, not in git) with the new wording.
- **Commit message:** Log prompt 9 (narration rewrite)

## 10

- **Date:** 2026-11-27
- **Tool:** Claude Code
- **Prompt:**

  ```
  Keep my wording
  ```

- **What changed:** No changes; the narration keeps the owner's wording.
- **Commit message:** Log prompt 10 (keep narration wording)

## 11

- **Date:** 2026-11-28
- **Tool:** Claude Code
- **Prompt:**

  ```
  Hey Claude, so I rewired the original code, but only some of my lights are lighting up. And I was wondering if you could look over my code. I actually have two codes. I have one I did with Lucia, and I think you updated it. Maybe you can look at this code and tell me if I can run it.
  ```

- **What changed:** No files changed; checked the connected board and the sketches in the repo to troubleshoot why only some LEDs light up.
- **Commit message:** Log prompt 11 (only some LEDs lighting up)
