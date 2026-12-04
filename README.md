# python-bigram-model
This is a bigram word prediction model I made in python, using only built-in libraries.
## Important Info
This program will create a csv file for training data when run if one is not already in the directory.
When you run it, it will ask for training data. This is in the form of lowercase words/sentences without punctuation that are separated by a space i.e "the quick brown fox jumps over the lazy dog". If you don't want to input training data each time, you can leave it blank, however make sure you have put in training data previously as if not it will not generate anything.

## Features
- Bigram based word prediction
- Persistent CSV training data
- frequency weighted random generation
- prints out generated text as one sentence
## Requirements
- Python 3
- Built-in csv and random packages
- No external packages needed
## Example Training Data

the cat sat on the mat the cat ate the fish the cat sat by the window the dog sat on the mat the dog chased the cat the dog ate the fish the cat chased the mouse the mouse ran into the house the cat watched the mouse the dog watched the cat the sun rose over the hills the sun was bright the sky was blue the birds flew over the trees the birds sang in the morning the cat watched the birds the dog slept in the sun the sun was warm the sky was clear the birds flew over the house the cat sat by the window the dog slept on the mat the mouse ran into the house the cat chased the mouse the dog watched the cat the birds sang in the morning the sun rose over the hills
