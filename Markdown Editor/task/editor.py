if __name__ == '__main__':

    formatters = "plain bold italic header link inline-code new-line ordered-list unordered-list !help !done".split()
    s = ''
    lists = []

    def help():
        print("Available formatters:", " ".join(formatters[:-2]))
        print("Special commands:", " ".join(formatters[-2:]))

    def done():
        with open('output.md', 'w') as output:
            output.write(s)
        exit()

    def header():
        global s
        while True:
            level = input("Level: ")
            if level in ["1", "2", "3", "4", "5", "6"]:
                level = int(level)
                break
            else:
                print("The level should be within the range of 1 to 6")
                continue
        text = input("Text: ")
        s += level * "#" + " " + text + "\n"
        print(s)

    # Lambdas for simpler formatters
    plain = lambda: add_text(input("Text: "))
    bold = lambda: add_text("**" + input("Text: ") + "**")
    italic = lambda: add_text("*" + input("Text: ") + "*")
    link = lambda: add_text("[" + input("Label: ") + "](" + input("URL: ") + ")")
    inline_code = lambda: add_text("`" + input("Text: ") + "`")
    new_line = lambda: add_text("\n")

    # Helper function for lambdas to append and print
    def add_text(text):
        global s
        s += text
        print(s)
    def ordered_list(user_input):
        global s, lists
        elements = ["First element", "Second element", "Third element"]
        rows = int(input("Number of rows: "))
        while rows <= 0:
            print("The number of rows should be greater than 0")
            rows = int(input("Number of rows: "))
        if user_input == 'ordered-list':
            input_list = [f'{i}. ' + input(f"Row #{i}: ") + '\n' for i in range(1, rows + 1)]
        else:
            input_list = ['* ' + input(f"Row #{i}: ") + '\n' for i in range(1, rows + 1)]
        s += ''.join(input_list)

        print(s[:])
    while True:
        user_input = input("Choose a formatter: > ")

        if user_input == '!help':
            help()
        elif user_input == '!done':
            done()
        elif user_input == 'plain':
            plain()
        elif user_input == 'bold':
            bold()
        elif user_input == 'italic':
            italic()
        elif user_input == 'header':
            header()
        elif user_input == 'link':
            link()
        elif user_input == 'inline-code':
            inline_code()
        elif user_input == 'new-line':
            new_line()
        elif user_input == 'ordered-list' or user_input == 'unordered-list':
            ordered_list(user_input)
        else:
            print("Unknown formatting type or command")


