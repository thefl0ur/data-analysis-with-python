#!/usr/bin/env python3

def word_frequencies(filename):
    data = {}
    with open(filename, 'r') as f:
        for line in f:
            words = line.split()
            for word in words:
                word = word.strip("""!"#$%&'()*,-./:;?@[]_""")
                if word not in data:
                    data[word] = 0
                data[word] += 1
    
    return data

def main():
    pass

if __name__ == "__main__":
    main()
