#!/usr/bin/env python3
"""Build page/words.js (the data the page reads) from tools/words_src.txt, the sound islands and their characters below.

    python3 stories/sound_safari/tools/make_words.py

Standard library only. After changing words or character lines run tools/check_words.py, then tools/make_audio.py."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__)); STORY = os.path.dirname(HERE)
P = "en_US-lessac-medium"; A = "en_US-amy-medium"; R = "en_US-ryan-medium"; J = "en_GB-jenny_dioco-medium"; AL = "en_GB-alan-medium"; N = "en_GB-northern_english_male-medium"

# The clear voice that models every practice word and guides the child. Slowish, unpitched.
NARRATOR = {"engine": "piper", "voice": P, "stretch": 1.15, "pitch": 1.0}
SLOW_STRETCH = 1.7         # the "slow" model of each word: the same voice, the whole word, drawn out

def v(voice, pitch, stretch): return {"engine": "piper", "voice": voice, "pitch": pitch, "stretch": stretch}

GROUPS = [("early", "Early sounds"), ("middle", "Middle sounds"), ("later", "Later sounds"), ("blends", "Blends and r vowels")]

# id, letters shown, group, colour, landmark, character. In every text the letters in [ ] spell the island's sound (they are highlighted in captions).
SOUNDS = [
 dict(id="p", label="p", say="p as in pig", group="early", color="#ff8a5c", landmark="lighthouse",
      who=dict(name="Penny", kind="penguin", title="Penny the Penguin", look="a round pirate penguin with a red bandana", quirk="pops up and down like popcorn",
               voice=v(A, 1.22, 0.98), intro="Hi! I'm Penny the penguin. Listen for my popping sound in pig, pie and pizza.",
               catch="[P]o[p], [p]o[p], [p]o[p]! [P]ass the [p]o[p]corn, [P]enny!",
               sentences=["[P]enny [p]uts a [p]ie in the [p]an.", "The [p]u[pp]y has a [p]ink [p]aw.", "A ha[pp]y [p]ig sits on the ma[p]."],
               praise=["Popping good!", "Perfect, partner!"])),
 dict(id="b", label="b", say="b as in ball", group="early", color="#c98a4b", landmark="hut",
      who=dict(name="Benny", kind="bear", title="Benny the Bear", look="a big brown bear in a blue bow tie", quirk="bounces and booms",
               voice=v(R, 0.78, 1.12), intro="Hello. I'm Benny the bear. Listen for my bouncy sound in ball, bee and banana.",
               catch="[B]ig [b]ouncy [b]u[bb]les! [B]oom, [b]oom, [b]oom!",
               sentences=["[B]enny the [b]ear has a [b]ig [b]all.", "The [b]a[b]y [b]unny is in [b]ed.", "A [b]ee sat on the [b]oat."],
               praise=["Beautiful!", "Big bear hug for you!"])),
 dict(id="m", label="m", say="m as in moon", group="early", color="#b98bd9", landmark="palms",
      who=dict(name="Momo", kind="monkey", title="Momo the Monkey", look="a small monkey who is always munching a mango", quirk="rubs a full tummy",
               voice=v(J, 1.12, 0.95), intro="Hello! I'm Momo the monkey. Listen for my humming sound in moon, milk and mango.",
               catch="[M]unch, [m]unch! [M]ore [m]angoes for [M]o[m]o!",
               sentences=["[M]o[m]o the [m]onkey sees the [m]oon.", "[M]y [m]o[mm]y [m]akes le[m]on [m]uffins.", "The ca[m]el is at ho[m]e."],
               praise=["Marvellous!", "Mmm, that was magic!"])),
 dict(id="h", label="h", say="h as in hat", group="early", color="#f2b33d", landmark="tent",
      who=dict(name="Hattie", kind="hippo", title="Hattie the Hippo", look="a happy hippo under a huge hat", quirk="laughs until her hat hops",
               voice=v(AL, 0.9, 1.1), intro="Hello, hello! I'm Hattie the hippo. Listen for my breathy sound in hat, hen and honey.",
               catch="[H]a, [h]a, [h]a! [H]ello, [h]ello! [H]attie [h]as a [h]uge [h]at!",
               sentences=["[H]attie the [h]ippo [h]as a [h]at.", "The [h]en [h]ops on the [h]ouse.", "[H]old the [h]oney in your [h]and."],
               praise=["Hooray!", "Ha ha, how handsome!"])),
 dict(id="w", label="w", say="w as in water", group="early", color="#5cc8d9", landmark="windmill",
      who=dict(name="Wally", kind="walrus", title="Wally the Walrus", look="a wobbly walrus with white tusks and a woolly scarf", quirk="wobbles from side to side",
               voice=v(N, 0.85, 1.15), intro="Well, hello. I'm Wally the walrus. Listen for my windy sound in water, wave and window.",
               catch="[W]ibble, [w]obble! [W]ally [w]addles to the [w]ater!",
               sentences=["[W]ally the [w]alrus [w]ashes the [w]indow.", "The [wh]ale [w]aves in the [w]ater.", "[W]e [w]alk a[w]ay with a [w]agon."],
               praise=["Wow, wow, wow!", "Wonderful work!"])),
 dict(id="n", label="n", say="n as in nose", group="early", color="#7d8fe0", landmark="tower",
      who=dict(name="Nelly", kind="owl", title="Nelly the Night Owl", look="a sleepy owl in a nightcap", quirk="nods off and wakes with a start",
               voice=v(A, 0.92, 1.3), intro="Oh, hello. I'm Nelly the night owl. Listen for my nosy sound in net, nut and nine.",
               catch="[N]ot [n]ow. [N]elly [n]eeds [n]i[n]e more [n]aps.",
               sentences=["[N]elly has a [n]est at [n]ight.", "[N]i[n]e [n]uts are [n]ear my [kn]ee.", "The bu[nn]y has a ti[n]y [n]ose."],
               praise=["Nice one.", "Neat and nifty."])),
 dict(id="d", label="d", say="d as in dog", group="early", color="#59c36a", landmark="volcano",
      who=dict(name="Dizzy", kind="dino", title="Dizzy the Dinosaur", look="a green dinosaur with orange spikes", quirk="dances until he is dizzy",
               voice=v(R, 1.15, 0.95), intro="Hi! I'm Dizzy the dinosaur. Listen for my drumming sound in dog, doll and dance.",
               catch="[D]um, [d]ee, [d]um! [D]izzy the [d]ino [d]oes a [d]ance!",
               sentences=["[D]izzy [d]igs in the mu[d].", "My [d]a[d] has a [d]og an[d] a [d]uck.", "The [d]oll is un[d]er the be[d]."],
               praise=["Dazzling!", "Dino-mite! Well done!"])),
 dict(id="t", label="t", say="t as in ten", group="early", color="#ff9f43", landmark="tent",
      who=dict(name="Tilly", kind="tiger", title="Tilly the Tiger", look="a tiny tiger in a tutu", quirk="tiptoes on ten tiny toes",
               voice=v(J, 1.3, 0.95), intro="Hello! I'm Tilly the tiger. Listen for my tapping sound in ten, toy and taxi.",
               catch="[T]ip [t]oe, [t]ip [t]oe! [T]en [t]iny [t]oes!",
               sentences=["[T]illy the [t]iger has [t]en [t]oys.", "A ca[t] sa[t] on the ma[t].", "[T]wo [t]urtles [t]ake a [t]axi."],
               praise=["Terrific!", "Top marks from Tilly!"])),
 dict(id="k", label="k", say="k as in key", group="middle", color="#e8c547", landmark="castle",
      who=dict(name="King Coco", kind="cat", title="King Coco the Cat", look="a calm cat king with a crown and a cape", quirk="cooks cake and curls his tail",
               voice=v(AL, 1.0, 1.12), intro="Good day. I am King Coco the cat. Listen for my kicking sound in key, cow and cake.",
               catch="[C]ool [c]ats [c]an [c]oo[k] [c]arrot [c]a[k]e!",
               sentences=["[K]ing [C]o[c]o [k]eeps a [k]ey in his [c]oat.", "The [c]ow [k]i[ck]s a [c]an.", "A du[ck] ba[k]es a [c]oo[k]ie."],
               praise=["Capital! A crown for you.", "Quite correct!"])),
 dict(id="g", label="g", say="g as in goat", group="middle", color="#9ccc65", landmark="hut",
      who=dict(name="Gigi", kind="goat", title="Gigi the Goat", look="a giggling goat with a green bell", quirk="giggles so much she shakes",
               voice=v(A, 1.35, 0.9), intro="Hee hee! I'm Gigi the goat. Listen for my gulping sound in go, gum and gate.",
               catch="[G]i[gg]le, [g]i[gg]le! [G]o, [g]oats, [g]o!",
               sentences=["[G]i[g]i the [g]oat [g]ets a [g]ift.", "The [g]irl has a bi[g] ba[g].", "A fro[g] sat on a lo[g] in the [g]arden."],
               praise=["Good going!", "Great! Giggle, giggle!"])),
 dict(id="f", label="f", say="f as in fish", group="middle", color="#ff7b6b", landmark="palms",
      who=dict(name="Finn", kind="fox", title="Finn the Fox", look="a fluffy fox with a fishing hat", quirk="flicks his fluffy tail",
               voice=v(P, 1.1, 0.95), intro="Hi there! I'm Finn the fox. Listen for my fizzy sound in fish, fan and fork.",
               catch="[F]ee, [f]i, [f]o, [f]um! [F]inn [f]inds [f]ive [f]ish for [f]un!",
               sentences=["[F]inn the [f]ox has [f]our [f]ish.", "The ele[ph]ant [f]ell o[ff] the so[f]a.", "A lea[f] is on the roo[f]."],
               praise=["Fantastic!", "Fabulous! High five!"])),
 dict(id="y", label="y", say="y as in yes", group="middle", color="#f4d03f", landmark="mushroom",
      who=dict(name="Yoyo", kind="yak", title="Yoyo the Yak", look="a shaggy yellow yak with a yo-yo", quirk="yells yippee and yawns",
               voice=v(N, 1.2, 0.95), intro="Yoo hoo! I'm Yoyo the yak. Listen for my sound in yes, yellow and yummy.",
               catch="[Y]es, [y]es, [y]es! [Y]ummy [y]ellow [y]ogurt! [Y]ippee!",
               sentences=["[Y]o[y]o the [y]ak [y]awns in the [y]ard.", "[Y]ou have a [y]ellow [y]o-[y]o.", "[Y]es, the [y]am is [y]ummy."],
               praise=["Yes! Yippee!", "Yay for you!"])),
 dict(id="ng", label="ng", say="ng as in ring", group="middle", color="#d77fd0", landmark="tower",
      who=dict(name="Ping", kind="panda", title="Ping the Panda", look="a singing panda with a golden gong", quirk="sings and bangs a gong",
               voice=v(J, 1.05, 1.1), intro="Hello! I'm Ping the panda. Listen for my ringing sound at the end of ring, sing and song.",
               catch="Di[ng], do[ng], bi[ng], bo[ng]! Si[ng] alo[ng] with Pi[ng]!",
               sentences=["Pi[ng] can si[ng] a lo[ng] so[ng].", "The ki[ng] has a ri[ng].", "Ba[ng] the go[ng] in the morni[ng]."],
               praise=["Ding dong! Lovely!", "You are the king of the song!"])),
 dict(id="s", label="s", say="s as in sun", group="later", color="#4fc3a1", landmark="palms",
      who=dict(name="Sammy", kind="snake", title="Sammy the Snake", look="a sleepy striped snake in a nightcap", quirk="speaks very slowly and sways",
               voice=v(P, 0.92, 1.35), intro="Hello. I'm Sammy the snake. Listen for my long, soft sound in sun, sock and seal.",
               catch="[S]o [s]leepy. [S]ammy [s]ees [s]ix [s]illy [s]ocks in the [s]un.",
               sentences=["[S]ammy [s]its in the [s]un.", "[S]ix [s]eals [s]ail on the [s]ea.", "The mou[s]e ki[ss]es a moo[s]e on the bu[s]."],
               praise=["Super.", "So, so smooth."])),
 dict(id="z", label="z", say="z as in zoo", group="later", color="#8e7cf0", landmark="windmill",
      who=dict(name="Zuzu", kind="zebra", title="Zuzu the Zebra", look="a zippy zebra in racing goggles", quirk="zooms and zigzags",
               voice=v(A, 1.1, 0.85), intro="Hi, hi! I'm Zuzu the zebra. Listen for my buzzing sound in zoo, zip and zebra.",
               catch="[Z]ip, [z]ap, [z]oom! [Z]u[z]u [z]ig[z]ags to the [z]oo!",
               sentences=["[Z]u[z]u the [z]ebra [z]ooms to the [z]oo.", "The li[z]ard i[s] la[z]y.", "Bee[s] bu[zz] by my no[s]e."],
               praise=["Zing! Amazing!", "Zippy and dazzling!"])),
 dict(id="l", label="l", say="l as in lion", group="later", color="#ffb347", landmark="lighthouse",
      who=dict(name="Lulu", kind="lion", title="Lulu the Lion", look="a gentle lion with a fluffy mane and a lollipop", quirk="sings la la la and sways",
               voice=v(J, 0.95, 1.15), intro="Hello, little one. I'm Lulu the lion. Listen for my singing sound in lion, leaf and lollipop.",
               catch="[L]a, [l]a, [l]a! [L]u[l]u [l]oves [l]emon [l]o[ll]ipops!",
               sentences=["[L]u[l]u the [l]ion [l]ikes [l]unch.", "The [l]adybug [l]ands on a [l]eaf.", "I see a ye[ll]ow ba[ll]oon on the hi[ll]."],
               praise=["Lovely!", "La la la, well done!"])),
 dict(id="r", label="r", say="r as in red", group="later", color="#e85d5d", landmark="volcano",
      who=dict(name="Rocky", kind="raccoon", title="Rocky the Raccoon", look="a racing raccoon in a red helmet", quirk="revs up and roars round",
               voice=v(R, 0.95, 0.92), intro="Hey! I'm Rocky the raccoon. Listen for my roaring sound in red, run and rocket.",
               catch="[R]eady? [R]ace! [R]ocky [r]oars down the [r]ed [r]oad!",
               sentences=["[R]ocky the [r]accoon [r]ides a [r]ocket.", "A [r]abbit [r]uns in the [r]ain.", "The pa[rr]ot has a ca[rr]ot."],
               praise=["Right on!", "Really roaring good!"])),
 dict(id="sh", label="sh", say="sh as in shoe", group="later", color="#f7a8c4", landmark="mushroom",
      who=dict(name="Shelly", kind="sheep", title="Shelly the Sheep", look="a shy woolly sheep with a shiny shell", quirk="hides behind her wool, then peeks",
               voice=v(A, 1.15, 1.2), intro="Oh, hello. I'm Shelly the sheep. Listen for my quiet sound in shoe, ship and shell.",
               catch="Hu[sh]! [Sh]y [Sh]elly [sh]ares her [sh]iny [sh]ells.",
               sentences=["[Sh]elly the [sh]eep has a [sh]oe.", "The [sh]ark is on a [sh]ip.", "Wa[sh] the di[sh] and the bru[sh]."],
               praise=["You shine!", "Sure and sharp. Well done."])),
 dict(id="ch", label="ch", say="ch as in chair", group="later", color="#c58b5a", landmark="hut",
      who=dict(name="Chip", kind="chipmunk", title="Chip the Chipmunk", look="a cheerful chipmunk with chubby cheeks", quirk="chomps cheese and sneezes achoo",
               voice=v(P, 1.4, 0.9), intro="Hi! I'm Chip the chipmunk. Listen for my choo choo sound in chair, cheese and chick.",
               catch="[Ch]oo, [ch]oo! [Ch]ip [ch]omps [ch]eese and [ch]erries. A[ch]oo!",
               sentences=["[Ch]ip the [ch]ipmunk sits on a [ch]air.", "The [ch]ick [ch]ews a pea[ch].", "The tea[ch]er has a wa[tch] at the bea[ch]."],
               praise=["Champion!", "Cheers! Achoo!"])),
 dict(id="j", label="j", say="j as in jam", group="later", color="#f5a623", landmark="tower",
      who=dict(name="Jojo", kind="giraffe", title="Jojo the Giraffe", look="a jolly giraffe who juggles jelly jars", quirk="jumps and juggles",
               voice=v(AL, 1.2, 1.0), intro="Hello! I'm Jojo the giraffe. Listen for my jumping sound in jam, jet and juice.",
               catch="[J]ump, [J]o[j]o, [j]ump! [J]uggle the [j]elly [j]ars!",
               sentences=["[J]o[j]o the [g]iraffe has [j]uice.", "A [g]iant [j]ar of [j]am is in the fri[dge].", "The [j]eep is on the bri[dge]."],
               praise=["Jolly good!", "Just right! Jump for joy!"])),
 dict(id="v", label="v", say="v as in van", group="later", color="#7fb3e6", landmark="lighthouse",
      who=dict(name="Vinnie", kind="beaver", title="Vinnie the Beaver", look="a beaver in a vest who drives a van", quirk="revs his van, vroom vroom",
               voice=v(N, 0.95, 1.0), intro="Hiya! I'm Vinnie the beaver. Listen for my humming, buzzy sound in van, vest and vase.",
               catch="[V]room, [v]room! [V]innie's [v]an is [v]ery, [v]ery fast!",
               sentences=["[V]innie the bea[v]er dri[v]es a [v]an.", "Fi[ve] bees are o[v]er the hi[ve].", "I lo[ve] my [v]iolet [v]est."],
               praise=["Very, very good!", "Vroom! Victory!"])),
 dict(id="th", label="th", say="th as in thumb", group="later", color="#6fcf97", landmark="palms",
      who=dict(name="Theo", kind="sloth", title="Theo the Sloth", look="a thoughtful sloth with thick glasses", quirk="thinks for a long time, then gives a thumbs up",
               voice=v(R, 0.85, 1.3), intro="Hello. I'm Theo the sloth. Listen for my soft sound in thumb, three and think.",
               catch="[Th]ank you. [Th]eo [th]inks [th]ree [th]ick [th]oughts.",
               sentences=["[Th]eo the slo[th] has a [th]umb.", "I [th]ink I have [th]ree tee[th].", "A mo[th] is on the pa[th]."],
               praise=["Thumbs up.", "Thank you. That was thoughtful."])),
 dict(id="dh", label="th", say="th as in this", group="later", color="#b0bec5", landmark="windmill",
      who=dict(name="Mother Feather", kind="goose", title="Mother Feather the Goose", look="a motherly goose in a feather bonnet", quirk="gathers everyone together under her wing",
               voice=v(J, 0.88, 1.1), intro="There, there. I am Mother Feather the goose. Listen for my buzzy sound in this, that and feather.",
               catch="[Th]is and [th]at, [th]ese and [th]ose, [th]ey all go toge[th]er!",
               sentences=["Mo[th]er Fea[th]er likes [th]is wea[th]er.", "[Th]at is my bro[th]er.", "[Th]ey are near my fa[th]er."],
               praise=["There you go!", "That is the one, dear."])),
 dict(id="sbl", label="s-blends", say="sp, st, sk, sm, sn, sw", group="blends", color="#4db6e6", landmark="castle",
      who=dict(name="Stella", kind="squirrel", title="Stella the Squirrel", look="a sporty squirrel on skates with a star scarf", quirk="spins on her skates",
               voice=v(P, 1.22, 1.0), intro="Hi! I'm Stella the squirrel. Listen for two sounds together in star, spoon and snail.",
               catch="[St]op, [sp]in, [sk]ip and [sm]ile! [St]ella is a [st]ar!",
               sentences=["[St]ella the [squ]irrel [sk]ates to [sch]ool.", "A [sn]ake and a [sn]ail [sw]ing.", "The [sp]ider has a [sp]oon and a [st]ar."],
               praise=["Stupendous!", "Smashing! You are a star!"])),
 dict(id="lbl", label="l-blends", say="bl, cl, fl, gl, pl, sl", group="blends", color="#ff8fb1", landmark="mushroom",
      who=dict(name="Flo", kind="flamingo", title="Flo the Flamingo", look="a clumsy pink flamingo in blue flippers", quirk="flips, flops and plops",
               voice=v(J, 1.2, 1.0), intro="Hello! I'm Flo the flamingo. Listen for two sounds together in blue, clap and fly.",
               catch="[Fl]ip, [fl]op, [pl]op! [Cl]ap for [Fl]o the [fl]amingo!",
               sentences=["[Fl]o the [fl]amingo has a [bl]ue [fl]ag.", "The [cl]own [pl]ays with [gl]ue.", "A [bl]ack [cl]oud is over the [pl]ane."],
               praise=["Clever clogs!", "Splendid! Clap, clap, clap!"])),
 dict(id="rbl", label="r-blends", say="br, cr, dr, fr, gr, pr, tr", group="blends", color="#66bb6a", landmark="volcano",
      who=dict(name="Frankie", kind="frog", title="Frankie the Frog", look="a proud green frog prince with a drum", quirk="drums and croaks",
               voice=v(P, 0.8, 1.1), intro="Greetings! I'm Frankie the frog. Listen for two sounds together in frog, tree and drum.",
               catch="[Cr]oak! [Fr]ankie [dr]ums and [gr]ins. [Br]avo!",
               sentences=["[Fr]ankie the [fr]og has a [gr]een [dr]um.", "The [tr]ain [br]ings [br]ead.", "A [cr]ab with a [cr]own sits by a [tr]ee."],
               praise=["Bravo!", "Great! Truly grand!"])),
 dict(id="vr", label="ar or er", say="r vowels: ar, or, er, air, ear", group="blends", color="#a1887f", landmark="castle",
      who=dict(name="Sir Burt", kind="turtle", title="Sir Burt the Turtle", look="an old turtle knight with a purple shell", quirk="never hurries, and bows slowly",
               voice=v(AL, 0.82, 1.25), intro="Good morning. I am Sir Burt the turtle. Listen for my growly vowel sounds in car, bird and door.",
               catch="S[ir] B[ur]t the t[ur]tle st[ar]ts f[ir]st and nev[er] hurries!",
               sentences=["S[ir] B[ur]t has a c[ar] on the f[ar]m.", "The b[ir]d and the b[ear] sh[are] a p[ear].", "F[our] h[or]ses are n[ear] the d[oor]."],
               praise=["Superb, my dear.", "First class, sir or madam."])),
]

# said by every character in their own voice
SHARED = {"p2": "You did it!", "p3": "Lovely trying!", "nearly": "So close! We will try that one again.", "later": "We will save that one for later.",
          "sent": "Now let us try my sentences."}

# said by the guide (the narrator voice)
GUIDE = {"welcome": "Welcome to Sound Safari! Tap an island to sail there.", "map": "Where shall we sail?", "gate": "Pick a gate.",
         "start": "Words with the sound at the start.", "middle": "Words with the sound in the middle.", "end": "Words with the sound at the end.",
         "tap": "Tap a balloon.", "listen": "Listen.", "turn": "Your turn! Say it.", "you": "Now listen to you.", "find": "Find the picture.",
         "which": "Which word did you hear?", "tryother": "Try the other one.", "yes": "Yes!", "done": "Round finished! Look at your stars.",
         "sticker": "A new sticker for your book.", "bye": "Great practising today. See you next time!"}

# Listening pairs: [target word, the word a child's swap often turns it into, what the contrast is]. Kept only when both words are in the list.
PAIRS = [("key", "tea", "k / t"), ("cap", "tap", "k / t"), ("call", "tall", "k / t"), ("can", "ten", "k / t"), ("back", "bat", "k / t"), ("bike", "bite", "k / t"), ("cape", "tape", "k / t"), ("kite", "tight", "k / t"),
         ("coat", "goat", "k / g"), ("cold", "gold", "k / g"), ("pick", "pig", "k / g"), ("back", "bag", "k / g"), ("duck", "dug", "k / g"),
         ("go", "dough", "g / d"), ("gate", "date", "g / d"), ("bug", "bud", "g / d"), ("big", "bid", "g / d"), ("dig", "did", "g / d"), ("game", "name", "g / n"), ("gum", "drum", "g / dr"),
         ("rake", "wake", "r / w"), ("ring", "wing", "r / w"), ("red", "wet", "r / w"), ("rag", "wag", "r / w"), ("ride", "wide", "r / w"), ("rip", "whip", "r / w"), ("run", "one", "r / w"), ("rain", "wait", "r / w"),
         ("light", "white", "l / w"), ("lake", "wake", "l / w"), ("leg", "wet", "l / w"), ("lawn", "yawn", "l / y"), ("less", "yes", "l / y"), ("luck", "yak", "l / y"),
         ("sink", "think", "s / th"), ("sick", "thick", "s / th"), ("mouse", "mouth", "s / th"), ("pass", "path", "s / th"), ("moss", "moth", "s / th"), ("sing", "thing", "s / th"),
         ("fin", "thin", "f / th"), ("free", "three", "f / th"), ("first", "thirsty", "f / th"),
         ("sip", "ship", "s / sh"), ("sew", "show", "s / sh"), ("seat", "sheet", "s / sh"), ("sock", "shop", "s / sh"), ("mess", "mash", "s / sh"),
         ("chip", "ship", "ch / sh"), ("chop", "shop", "ch / sh"), ("chew", "shoe", "ch / sh"), ("watch", "wash", "ch / sh"), ("catch", "cash", "ch / sh"), ("match", "mash", "ch / sh"), ("chair", "share", "ch / sh"), ("cheep", "sheep", "ch / sh"),
         ("sea", "tea", "s / t"), ("sew", "toe", "s / t"), ("sail", "tail", "s / t"), ("sip", "tip", "s / t"), ("sick", "tick", "s / t"), ("seal", "tool", "s / t"),
         ("fan", "pan", "f / p"), ("fig", "pig", "f / p"), ("fin", "pin", "f / p"), ("full", "pull", "f / p"), ("fork", "park", "f / p"),
         ("van", "fan", "v / f"), ("vet", "pet", "v / p"), ("vest", "best", "v / b"), ("vase", "face", "v / f"), ("vine", "pine", "v / p"),
         ("zip", "sip", "z / s"), ("zoo", "sew", "z / s"), ("buzz", "bus", "z / s"), ("peas", "peace", "z / s"), ("prize", "price", "z / s"),
         ("jam", "ham", "j / h"), ("jeep", "deep", "j / d"), ("jog", "dog", "j / d"), ("jet", "pet", "j / p"), ("jar", "car", "j / k"), ("jug", "bug", "j / b"),
         ("stop", "top", "st / t"), ("spin", "pin", "sp / p"), ("snail", "nail", "sn / n"), ("spot", "pot", "sp / p"), ("stick", "tick", "st / t"), ("school", "cool", "sk / k"), ("ski", "key", "sk / k"),
         ("swing", "wing", "sw / w"), ("snap", "nap", "sn / n"), ("sweet", "wheat", "sw / w"), ("small", "mall", "sm / m"), ("star", "car", "st / k"), ("step", "pet", "st / p"),
         ("clap", "cap", "cl / c"), ("slip", "sip", "sl / s"), ("sled", "sad", "sl / s"), ("plane", "pin", "pl / p"), ("glow", "go", "gl / g"), ("slide", "side", "sl / s"), ("sleep", "seat", "sl / s"), ("plate", "late", "pl / l"), ("flat", "fat", "fl / f"), ("play", "pay", "pl / p"), ("fly", "pie", "fl / p"),
         ("tree", "tea", "tr / t"), ("trip", "tip", "tr / t"), ("frog", "fog", "fr / f"), ("grow", "go", "gr / g"), ("drip", "dip", "dr / d"), ("crow", "cow", "cr / c"), ("train", "rain", "tr / r"), ("tray", "day", "tr / d"), ("truck", "duck", "tr / d"),
         ("yes", "less", "y / l"), ("yam", "jam", "y / j"), ("yell", "bell", "y / b"),
         ("they", "day", "dh / d"), ("then", "ten", "dh / t"),
         ("pig", "big", "p / b"), ("pie", "bee", "p / b"), ("pan", "bun", "p / b"), ("pen", "ten", "p / t"), ("pet", "net", "p / n"),
         ("ball", "wall", "b / w"), ("bee", "tea", "b / t"), ("bat", "mat", "b / m"), ("bed", "red", "b / r"), ("boat", "coat", "b / k"),
         ("moon", "bun", "m / b"), ("man", "pan", "m / p"), ("mix", "six", "m / s"), ("mail", "nail", "m / n"),
         ("hat", "cat", "h / k"), ("hen", "ten", "h / t"), ("hop", "top", "h / t"), ("hay", "day", "h / d"), ("hut", "nut", "h / n"),
         ("wet", "net", "w / n"), ("win", "pin", "w / p"), ("wave", "cave", "w / k"), ("wing", "ring", "w / r"), ("wake", "rake", "w / r"), ("white", "light", "w / l"),
         ("net", "pet", "n / p"), ("nut", "hut", "n / h"), ("nail", "tail", "n / t"), ("knee", "bee", "n / b"), ("no", "go", "n / g"),
         ("dog", "log", "d / l"), ("dot", "pot", "d / p"), ("dice", "mice", "d / m"), ("day", "hay", "d / h"), ("dip", "tip", "d / t"), ("down", "town", "d / t"),
         ("tea", "key", "t / k"), ("tap", "cap", "t / k"), ("tall", "call", "t / k"), ("toe", "go", "t / g"), ("two", "zoo", "t / z"), ("tie", "pie", "t / p"),
         ("ring", "king", "ng: same ending"), ("sing", "sit", "ng / t"), ("long", "log", "ng / g"), ("bang", "bag", "ng / g"), ("hang", "ham", "ng / m"), ("song", "sock", "ng / k"),
         ("car", "cow", "ar / ow"), ("bird", "bed", "er / e"), ("fork", "fog", "or / o"), ("farm", "fan", "ar / a"), ("hear", "hay", "ear / ay"), ("four", "fog", "or / o"), ("door", "dot", "or / o"), ("park", "pack", "ar / a"), ("card", "cat", "ar / a"),
         ("goat", "coat", "g / k"), ("gold", "cold", "g / k"), ("game", "name", "g / n"), ("go", "no", "g / n"), ("bag", "back", "g / k"), ("dig", "dip", "g / p"), ("log", "lock", "g / k"), ("bug", "bus", "g / s"), ("wig", "win", "g / n"), ("go", "toe", "g / t"), ("ship", "sip", "sh / s"), ("show", "sew", "sh / s"), ("sheet", "seat", "sh / s"), ("shoe", "chew", "sh / ch"), ("shop", "chop", "sh / ch"), ("ship", "chip", "sh / ch"), ("wash", "watch", "sh / ch"), ("cash", "catch", "sh / ch"), ("share", "chair", "sh / ch"), ("shoe", "two", "sh / t"), ("shell", "bell", "sh / b"), ("think", "sink", "th / s"), ("thick", "sick", "th / s"), ("mouth", "mouse", "th / s"), ("path", "pass", "th / s"), ("moth", "moss", "th / s"), ("thin", "fin", "th / f"), ("three", "free", "th / f"), ("thing", "sing", "th / s"), ("thick", "tick", "th / t"), ("car", "jar", "ar: same vowel"), ("bear", "pear", "air: same vowel"), ("door", "four", "or: same vowel"), ("hear", "near", "ear: same vowel"), ("fire", "tire", "ire: same vowel"), ("corn", "horn", "or: same vowel"), ("farm", "arm", "ar: same vowel"), ("fur", "four", "er / or"), ("far", "fur", "ar / er"), ("car", "core", "ar / or")]
# a "pair" is only a fair listening contrast if the two words differ in one sound; these do (checked by hand, General American):
TRUE_PAIRS = {("key", "tea"), ("cap", "tap"), ("call", "tall"), ("back", "bat"), ("bike", "bite"), ("cape", "tape"), ("coat", "goat"), ("cold", "gold"), ("back", "bag"),
              ("rake", "wake"), ("ring", "wing"), ("rag", "wag"), ("run", "one"), ("light", "white"), ("lake", "wake"), ("lawn", "yawn"), ("less", "yes"),
              ("sink", "think"), ("sick", "thick"), ("mouse", "mouth"), ("pass", "path"), ("moss", "moth"), ("sing", "thing"), ("fin", "thin"), ("free", "three"),
              ("sip", "ship"), ("sew", "show"), ("seat", "sheet"), ("chip", "ship"), ("chop", "shop"), ("chew", "shoe"), ("watch", "wash"), ("catch", "cash"), ("match", "mash"), ("chair", "share"),
              ("sea", "tea"), ("sew", "toe"), ("sail", "tail"), ("sip", "tip"), ("sick", "tick"), ("fan", "pan"), ("fig", "pig"), ("fin", "pin"), ("full", "pull"),
              ("van", "fan"), ("vet", "pet"), ("vest", "best"), ("vase", "face"), ("vine", "pine"), ("zip", "sip"), ("buzz", "bus"), ("peas", "peace"), ("prize", "price"),
              ("jam", "ham"), ("jeep", "deep"), ("jog", "dog"), ("jet", "pet"), ("jar", "car"), ("jug", "bug"),
              ("stop", "top"), ("spin", "pin"), ("snail", "nail"), ("spot", "pot"), ("stick", "tick"), ("school", "cool"), ("ski", "key"), ("swing", "wing"), ("snap", "nap"), ("sweet", "wheat"),
              ("clap", "cap"), ("slip", "sip"), ("glow", "go"), ("slide", "side"), ("plate", "late"), ("tree", "tea"), ("trip", "tip"), ("frog", "fog"), ("grow", "go"), ("drip", "dip"), ("crow", "cow"), ("train", "rain"), ("tray", "day"),
              ("yes", "less"), ("yam", "jam"), ("yell", "bell"), ("they", "day"), ("then", "ten"),
              ("pig", "big"), ("pen", "ten"), ("pet", "net"), ("ball", "wall"), ("bee", "tea"), ("bat", "mat"), ("bed", "red"), ("boat", "coat"), ("man", "pan"), ("mix", "six"), ("mail", "nail"),
              ("hat", "cat"), ("hen", "ten"), ("hop", "top"), ("hay", "day"), ("hut", "nut"), ("wet", "net"), ("win", "pin"), ("wave", "cave"), ("wing", "ring"), ("wake", "rake"), ("white", "light"),
              ("net", "pet"), ("nut", "hut"), ("nail", "tail"), ("knee", "bee"), ("no", "go"), ("dog", "log"), ("dot", "pot"), ("dice", "mice"), ("day", "hay"), ("dip", "tip"), ("down", "town"),
              ("tea", "key"), ("tap", "cap"), ("tall", "call"), ("toe", "go"), ("two", "zoo"), ("tie", "pie"), ("long", "log"), ("bang", "bag"), ("hang", "ham")} | {(a, b) for a, b, _ in PAIRS[-40:]}

# the word and picture that stand for each island on the map
KEYS = {"p": ("pig", "🐷"), "b": ("ball", "⚽"), "m": ("moon", "🌙"), "h": ("hat", "🎩"), "w": ("water", "💧"), "n": ("nose", "👃"), "d": ("dog", "🐕"), "t": ("ten", "🔟"),
        "k": ("key", "🔑"), "g": ("goat", "🐐"), "f": ("fish", "🐟"), "y": ("yellow", "🟡"), "ng": ("ring", "💍"), "s": ("sun", "☀️"), "z": ("zebra", "🦓"), "l": ("lion", "🦁"),
        "r": ("rainbow", "🌈"), "sh": ("ship", "🚢"), "ch": ("cheese", "🧀"), "j": ("juice", "🧃"), "v": ("van", "🚐"), "th": ("thumb", "👍"), "dh": ("this", "👇"),
        "sbl": ("star", "⭐"), "lbl": ("blue", "🔵"), "rbl": ("tree", "🌳"), "vr": ("car", "🚗")}
LABELS = {"sbl": "st sp sn", "lbl": "bl fl gl", "rbl": "br tr gr", "vr": "ar or er"}

POS = {"I": "start", "M": "middle", "F": "end"}

def split_marks(text):
    """'[P]o[p]corn' -> ('Popcorn', [[0, 1], [2, 3]])"""
    out = ""; spans = []; i = 0
    for m in re.finditer(r"\[([^\]]+)\]", text):
        out += text[i:m.start()]; spans.append([len(out), len(out) + len(m.group(1))]); out += m.group(1); i = m.end()
    return out + text[i:], spans

def guess_syllables(w):
    w = re.sub(r"[^a-z]", "", w.lower()); n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and not w.endswith(("le", "ee", "ie", "ye")) and n > 1: n -= 1
    return max(1, n)

def read_words(problems):
    words = []; cur = None
    for ln in open(os.path.join(HERE, "words_src.txt"), encoding="utf-8"):
        ln = ln.strip()
        if not ln or (ln.startswith("#") and not ln.startswith("##")): continue
        if ln.startswith("##"):
            cur = ln[2:].split(); continue
        for tok in ln.split():
            parts = tok.split(":"); raw = parts[0].replace("_", " "); emoji = parts[1] if len(parts) > 1 else ""; syl = int(parts[2]) if len(parts) > 2 and parts[2] else 1
            word, spans = split_marks(raw)
            if len(spans) != 1: problems.append(f"{raw}: needs exactly one [ ] mark"); continue
            a, b = spans[0]; rest = word[b:]
            where = "I" if a == 0 else "F" if rest in ("", "e", "s") and not (rest == "s") else "M"
            if rest == "" or rest == "e": where = "I" if a == 0 and len(word) > b + 1 else ("F" if a > 0 else "I")
            if a == 0 and rest in ("", "e"): where = "I"                     # a whole-word mark such as [air]
            if where != cur[1]: problems.append(f"{word}: listed under {cur[0]} {cur[1]} but the mark is at the {POS[where]}")
            if syl == 1 and guess_syllables(word) != 1 or syl != 1 and guess_syllables(word) == 1: problems.append(f"{word}: syllables given as {syl}, a rough count says {guess_syllables(word)} (check by ear)")
            words.append({"w": word, "s": cur[0], "p": cur[1], "n": syl, "e": emoji, "h": [a, b]})
    return words

def main():
    problems = []; words = read_words(problems); known = {w["w"] for w in words}
    isle = {"c": "k", "st": "sbl", "sp": "sbl", "sn": "sbl", "sk": "sbl", "sw": "sbl", "sm": "sbl", "cl": "lbl", "sl": "lbl", "pl": "lbl", "gl": "lbl", "fl": "lbl",
            "tr": "rbl", "fr": "rbl", "gr": "rbl", "dr": "rbl", "cr": "rbl", "ar": "vr", "or": "vr", "er": "vr", "air": "vr", "ear": "vr", "ire": "vr"}
    def home(what): k = re.split(r"[ :]", what)[0]; return isle.get(k, k)
    pairs = []; seen = set(); homes = []
    for a, b, what in PAIRS:
        if (a, b) not in TRUE_PAIRS or a not in known or b not in known or (a, b) in seen: continue
        seen.add((a, b)); pairs.append([a, b, what.replace("dh", "th")]); homes.append(home(what))
    sounds = []
    for s in SOUNDS:
        who = dict(s["who"]); who["catch"], who["catch_hi"] = split_marks(who["catch"])
        sent = [split_marks(x) for x in who.pop("sentences")]; who["sentences"] = [{"t": t, "h": h} for t, h in sent]
        d = {k: s[k] for k in ("id", "label", "say", "group", "color", "landmark")}; d["who"] = who; d["label"] = LABELS.get(s["id"], s["label"]); d["short"] = {"sbl": "st…", "lbl": "bl…", "rbl": "br…", "vr": "ar…"}.get(s["id"], d["label"]); d["key"], d["pic"] = KEYS[s["id"]]
        d["say"] = s["say"] if s["group"] == "blends" else f"{s['label']} as in {d['key']}"; d["say"] = {"sbl": "s blends, as in star", "lbl": "l blends, as in blue", "rbl": "r blends, as in tree", "vr": "r vowels, as in car"}.get(s["id"], d["say"])
        d["pairs"] = [p for p, h in zip(pairs, homes) if h == s["id"]]
        sounds.append(d)
    data = {"note": "Practice material written by a language model, General American pronunciation. Not written or checked by a speech therapist: have the child's therapist review it.",
            "accent": "General American", "narrator": NARRATOR, "slow_stretch": SLOW_STRETCH, "groups": [{"id": a, "name": b} for a, b in GROUPS],
            "sounds": sounds, "shared": SHARED, "guide": GUIDE,
            "words": [[w["w"], w["s"], w["p"], w["n"], w["e"], w["h"][0], w["h"][1]] for w in words]}
    out = os.path.join(STORY, "page", "words.js")
    with open(out, "w", encoding="utf-8") as f:
        f.write("// Built by tools/make_words.py from tools/words_src.txt. Do not edit by hand.\n// Each word: [word, sound id, position (I start, M middle, F end), syllables, picture, first and last+1 index of the target letters]\n")
        f.write("window.SAFARI = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")
    print(f"wrote {os.path.relpath(out, STORY)}: {len(words)} words, {len(sounds)} sounds, {len(pairs)} listening pairs")
    for p in problems: print("  check:", p)
    if "--pairs" in sys.argv:
        for s in sounds: print(s["id"], [f"{a}/{b}" for a, b, _ in s["pairs"]])

if __name__ == "__main__":
    main()
