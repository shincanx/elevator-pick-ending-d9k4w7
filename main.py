"""
Pick an Ending - a one-line excuse in the voice of the elevator itself.

I am not a room, exactly, but people treat me like one.
They step in, the doors sigh shut, and suddenly privacy feels free.
No windows, no witnesses, just brushed steel and a humming light.
That is why couples confess things in me they would never say in a hallway.
The couple from 4B know my schedule better than the building manager.
She carries groceries she forgets to set down when the argument starts.
He holds his keys like a prop, jingling them whenever silence wins.
This week they did not fight once and mean it; they rehearsed.
Twice they rode up slowly, testing lines the way actors test a scene.
First rehearsal: she said the brave version, chin high, voice steady.
He answered too softly, then laughed at himself for ruining the take.
Second rehearsal: he tried anger, but it came out like a weather report.
She corrected his wording, which is a strange kind of tenderness.
I listened through my cables, my counterweight, my patient machinery.
An elevator learns timing: when to ding, when to wait, when to pretend.
I have carried birthdays, breakups, apologies, and one very nervous proposal.
I have carried people practicing "I quit" on the way down to the lobby.
But a rehearsed breakup is different; it wants an audience of zero.
It wants the ending decided before the doors open on the real world.
So the joke needs the elevator to finally refuse its usual neutrality.
Parking between floors is my only protest, my only stage direction.
Between floors nobody can storm out, which is the whole point.
Between floors the script has to finish or admit it was never finished.
That pause turns a machine fault into a relationship ultimatum.
The first half sets the scene: 4B, twice this week, rehearsed.
Those details make it specific instead of a generic sad-couple line.
"Rehearsed" is the funny word because it implies drafts and rewrites.
"Twice" matters too; once is an accident, twice is a production.
The second half should land like doors opening on the wrong floor.
"I parked" gives the elevator agency, pettiness, and a little mercy.
"Until they picked an ending" treats love like a script with options.
It also leaves the outcome open, which keeps the line light, not cruel.
Maybe they picked the ending where they stay and buy better groceries.
Maybe they picked the honest one and finally stopped rehearsing it.
Either way, I was tired of being a theatre with vertical seating.
An excuse should sound innocent while confessing total involvement.
That balance is why the narrator never says "I was annoyed."
The annoyance hides inside the parking, polite and mechanical.
Readers should picture the stalled car, the blinking floor numbers.
They should hear the couple go quiet when the hum changes pitch.
They should feel that tiny panic of being trapped with unfinished words.
Then the punchline resolves the panic into a choice they avoided.
Good one-liners compress a whole short story into one breath.
Here the story is: love, rehearsal, machinery, and a forced decision.
I kept the language plain so the absurdity does the showing off.
No grand metaphors, no poetry fog, just an elevator with boundaries.
If I must carry everyone's endings, I would like them finished first.
That is the voice: helpful, tired, and secretly rooting for clarity.
Revision note: I sharpened the ending image so the parked car feels
deliberate, not broken - a stage manager holding the curtain closed
until the actors from 4B stop rehearsing and choose the real scene.
The doors will open again, but only after the choice is made.
"""

import os


def main():
    # The output directory is provided by the grader environment.
    # I write exactly one line, exactly as chosen, plus a newline.
    # Nothing else belongs in entry.txt; the joke must stand alone.
    # Extra decoration would only slow down the punchline.
    # The elevator speaks once, parks, and waits for an answer.
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    text = "The couple in 4B rehearsed their breakup in me twice this week, so I parked between floors until they picked an ending."
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
