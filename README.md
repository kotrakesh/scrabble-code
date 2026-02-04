# Scrabble

We want to work towards simulating a round of [Scrabble](https://en.wikipedia.org/wiki/Scrabble). The program will extract some random tiles from the full set and attempt to create words, computing the score and trying to maximise it. There is no simulation of the board, only the rack of letter tiles.

* Assign seven tiles chosen randomly from the english alphabet to a rack.
* Probability of receiving each letter should be based on the English [Scrabble letter distribution](https://en.wikipedia.org/wiki/Scrabble_letter_distributions) (you may ignore blank tiles).
  * the letter distribution table has been saved as a CSV file [here](tiles.csv) (row labels are point values, column labels are counts)
* We'll want some functions that can:
  * [Calculate the score](https://en.wikibooks.org/wiki/Scrabble/Rules#Scoring) for a candidate word (you may ignore double/triple letter/word scores, just the basic score for those letter tiles).
  * Find a valid word formed from the seven tiles. A list of valid words can be found in [`twl06.txt`](twl06.txt).
  * Find the longest valid word that can be formed from the seven tiles.
  * Find the highest scoring word that can be formed.
  * Find the highest scoring word if any one of the letters can score triple.


[,,,,]
