# Research: From a Ton to a Fingernail

The history of data storage in seven exhibits. Researched 4 December 2026. Spoken words are in `narration.txt`.
Web pages were used as data only. All geometry in the film is built from code; no images, models, fonts or sounds were downloaded.

## Timeline

| Year | What happened | Source |
|---|---|---|
| 1928 | IBM moved to cards with 80 columns and rectangular holes. Cards used one column of holes for each digit or letter. | [Computer History Museum (CHM): Punched cards](https://www.computerhistory.org/revolution/memory-storage/8/326), [IBM: The IBM punched card](https://www.ibm.com/history/punched-card) |
| 1952 | IBM announced the 726, its first magnetic tape storage unit. It could store 2 million digits on a reel and used coated plastic tape. | [CHM: Tape unit developed for data storage](https://www.computerhistory.org/storageengine/tape-unit-developed-for-data-storage/), [CHM: IBM 726](https://www.computerhistory.org/revolution/memory-storage/8/258/1032) |
| 1956 | IBM shipped the Model 350, the first commercial hard disk drive (June 1956, to Zellerbach Paper, San Francisco), part of the 305 RAMAC system. | [CHM: First commercial hard disk drive shipped](https://www.computerhistory.org/storageengine/first-commercial-hard-disk-drive-shipped/) |
| 1971 | IBM shipped its first floppy disk drive, the 23FD "Minnow", with a removable flexible 8-inch disk. | [CHM: Floppy disk loads mainframe computer data](http://www.computerhistory.org/storageengine/floppy-disk-loads-mainframe-computer-data/) |
| 1982 | Compact discs and CD players came on the market. | [K. Schouhamer Immink, The emergence of the compact disc (IEEE, via Philips)](https://www.philips.com/c-dam/corporate/research/technologies/cd/The-Emergence-of-the-Compact-Disc_v2.pdf) |
| 1984 | Fujio Masuoka, at Toshiba, invented flash memory, "named for its ability to erase data in a split second". | [CHM: Inventing memory, but feeling forgotten](https://www.computerhistory.org/revolution/story/256) |
| 2005 | The SD Association gave final approval to the microSD specification (13 July 2005). | [SD Association news release](https://www.sdcard.org/cms/wp-content/uploads/2020/11/2005_07_13_sdcard.pdf) |
| 2022 | Kioxia announced working prototypes of a 2 TB microSDXC card: sixteen stacked 1-terabit dies and an in-house controller. | [Kioxia news release, 28 September 2022](https://www.kioxia.com/en-jp/about/news/2022/20220928-1.html) |
| 2024 | A 2 TB microSD card (SanDisk Extreme Pro) was listed for sale. | [heise online, 11 October 2024](https://heise.de/-9978772) |

## Figures

| Figure | Value | Source |
|---|---|---|
| Punched card | 80 columns, 10 rows in the 1928 design; 7 3/8 x 3 1/4 inches | [IBM](https://www.ibm.com/history/punched-card) |
| IBM 726 reel | 2 million digits | [CHM](https://www.computerhistory.org/storageengine/tape-unit-developed-for-data-storage/) |
| IBM 726 buffers | vacuum columns let the tape start and stop quickly | [CHM](https://www.computerhistory.org/revolution/memory-storage/8/258/1032) |
| IBM 350 capacity | 5 million 6-bit characters (about 3.75 MB) | [CHM](https://www.computerhistory.org/storageengine/first-commercial-hard-disk-drive-shipped/) |
| IBM 350 disks | fifty 24-inch (61 cm) disks on one spindle, 1,200 rpm | same |
| IBM 350 size and weight | 5 ft high, 6 ft wide (1.52 x 1.83 m), over one ton, with a separate air compressor | same |
| IBM 350 access time | under 1 second on average (shown on screen only) | same |
| IBM 350 in cards | the equivalent of 62,500 punched cards (shown on screen) | [CHM exhibit](https://www.computerhistory.org/revolution/memory-storage/8/233) |
| 23FD floppy | 8-inch disk, 80 KB, about 3,000 punched cards | [CHM](http://www.computerhistory.org/storageengine/floppy-disk-loads-mainframe-computer-data/) |
| CD | 12 cm (120 mm) disc; 74 minutes of playing time | [Immink](https://www.philips.com/c-dam/corporate/research/technologies/cd/The-Emergence-of-the-Compact-Disc_v2.pdf) |
| CD data layout | pits on a spiral track; 2,048 user bytes in each Mode 1 sector; sector addresses count 75 to the second | [ECMA-130, 2nd edition](https://www.ecma-international.org/wp-content/uploads/ECMA-130_2nd_edition_june_1996.pdf) |
| microSD size | 11 x 15 x 1.0 mm | [SD Association](https://www.sdcard.org/developers/sd-standard-overview/capacity-sd-sdhc-sdxc-sduc/) |
| SDXC capacity range | more than 32 GB up to 2 TB | same |
| 2 TB prototype | sixteen 1-terabit dies of 3D flash, a controller, at most 0.8 mm thick where the dies are mounted | [Kioxia](https://www.kioxia.com/en-jp/about/news/2022/20220928-1.html) |

## Arithmetic

Units: 1 MB = 1,000,000 bytes and 1 TB = 1,000,000,000,000 bytes (decimal, as card makers count); 8 bits = 1 byte.

- **Tape in cards:** 2,000,000 digits / 80 per card = **25,000 cards**. (A digit takes one column.)
- **Drive in cards:** 5,000,000 characters / 80 = **62,500 cards** (CHM gives the same figure).
- **CD as a data disc:** 74 min x 60 s x 75 sectors x 2,048 bytes = **681,984,000 bytes (about 682 MB)**.
- **CD against the 1956 drive:** 681,984,000 / 3,750,000 = **181.9** ("more than a hundred and eighty").
- **The 1956 drive in bytes:** 5,000,000 characters x 6 bits = 30,000,000 bits = 3,750,000 bytes.
- **2 TB card against the drive:** 2,000,000,000,000 / 3,750,000 = **533,333** ("more than half a million").
- **Side by side:** 533,333 drives x 6 ft (1.8288 m) = 975,359 m = **about 975 km** ("over nine hundred kilometres"). This is width only, drives touching, without compressors.
- **Weight (not spoken):** 533,333 x more than one ton = more than 533,000 tons.
- **The prototype card:** 16 dies x 1 terabit = 16 terabits = **2 terabytes**.

## Uncertain or disputed

- **Bits or characters.** The 533,333 figure compares bits: the 1956 drive's characters were 6 bits each. Counting one old character as one modern byte gives 2 TB / 5 million = 400,000 drives, and about 730 km side by side. The film uses the bit comparison.
- **"First drive" dates.** June 1956 is CHM's date for the first shipment. IBM announced RAMAC in September 1956, and other accounts put production shipments in 1957.
- **Capacity of the drive.** Popular accounts often say "5 MB". That is 5 million characters; the film counts 3.75 MB, as CHM does.
- **Which ton.** CHM says "over one ton" without saying which ton, and that the figure includes the air compressor.
- **Tape reel.** Sources disagree on the 726's reel length and byte capacity; only CHM's "2 million digits" is used. The reels and cabinet drawn are generic.
- **CD capacity.** 650 MiB and 700 MB are both quoted for CDs; longer discs exist. The figure used is worked out for a 74-minute disc in Mode 1.
- **CD dates and size.** Compact discs of 1982 carried music; data discs (CD-ROM) came later. The planned playing time was about 60 minutes before the 12 cm disc allowed 74. The Beethoven story behind it is not used.
- **Flash memory dates.** CHM gives 1984. Some accounts date Masuoka's first work to 1980, and NAND flash to 1987.
- **microSD.** It grew out of SanDisk's TransFlash card (2004); 2005 is the date of the standard.
- **"The size of a fingernail"** is an everyday comparison, not a measurement; fingernails vary.
- **"Cards like it now hold two terabytes."** True of cards on sale from late 2024 according to the sources above; the card in the film is a generic one.
- **Inside the card.** Kioxia states the number and size of the dies, that there is a controller, and the maximum thickness. How the parts are arranged, their colours, the shell and the board in the film are an illustration, not Kioxia's design. It describes a 2022 prototype, not every 2 TB card.
- **Scale in the film.** The 1956 drive, its 61 cm disks and the 1.7 m figure are at true size. The punched card, floppy, CD, flash chip and memory card are enlarged. Only a few hundred of the 533,333 drives are drawn. The tape machine is not to a stated size.
- **Not verified.** The hole pattern on the card is illustrative (one digit punched per column), not a real record. The flash chip's package and pins are generic.
- **What the drawings are.** The 1956 drive, its cabinet, compressor and arm are a simplified model built to CHM's sizes, not a replica. The floppy's jacket and sticker are a generic 8-inch disk, not a copy of the 23FD's.
- **"The controller manages the data"** is a general description of what a card's controller does; Kioxia's release names the controller but does not describe it.
