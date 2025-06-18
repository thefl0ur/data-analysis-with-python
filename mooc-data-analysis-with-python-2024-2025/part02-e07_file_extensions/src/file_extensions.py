#!/usr/bin/env python3

def file_extensions(filename):
    data = {}
    no_ext = []
    with open(filename, 'r') as f:
        for line in f:
            line = line.strip()
            if line.find(".") == -1:
                no_ext.append(line)
            else:
                ext = line.split(".")[-1]
                if ext not in data:
                    data[ext] = []
                data[ext].append(line)


    return (no_ext, data)

def main():
    # for filename in sys.argv[1:]:
    no_ext, data = file_extensions("src/filenames.txt")
    print(f"{len(no_ext)} files with no extension")
    for k, v in data.items():
        print(f"{k} {len(v)}")

if __name__ == "__main__":
    main()
