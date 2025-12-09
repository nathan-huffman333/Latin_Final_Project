import shutil

ascii_art_dict = {
    ' ': [
        '      ',
        '      ',
        '      ',
        '      ',
        '      '],
    
    'A': [
        '##### ',
        '#   # ',
        '##### ',
        '#   # ',
        '#   # '],
    
    'B': [
        '####  ',
        '#   # ',
        '####  ',
        '#   # ',
        '####  '],
    
    'C': [
        '##### ',
        '#     ',
        '#     ',
        '#     ',
        '##### '],
    
    'D': [
        '####  ',
        '#   # ',
        '#   # ',
        '#   # ',
        '####  '],
    
    'E': [
        '##### ',
        '#     ',
        '##### ',
        '#     ',
        '##### '],

    'F': [
        '##### ',
        '#     ',
        '##### ',
        '#     ',
        '#     '],
    
    'G': [
        '##### ',
        '#     ',
        '#  ## ',
        '#   # ',
        '##### '],

    'H': [
        '#   # ',
        '#   # ',
        '##### ',
        '#   # ',
        '#   # '],

    'I': [
        '##### ',
        '  #   ',
        '  #   ',
        '  #   ',
        '##### '],

    'J': [
        '    # ',
        '    # ',
        '    # ',
        '#   # ',
        '##### '],
    
    'K': [
        '#   # ',
        '#  #  ',
        '# #   ',
        '#  #  ',
        '#   # '],
    
    'L': [
        '#     ',
        '#     ',
        '#     ',
        '#     ',
        '##### '],
        
    'M': [
        '#   # ',
        '## ## ',
        '# # # ',
        '#   # ',
        '#   # '],
    
    'N': [
        '#   # ',
        '##  # ',
        '# # # ',
        '#  ## ',
        '#   # '],
    
    'O': [
        '##### ',
        '#   # ',
        '#   # ',
        '#   # ',
        '##### '],
    
    'P': [
        '##### ',
        '#   # ',
        '##### ',
        '#     ',
        '#     '],
    
    'Q': [
        '##### ',
        '#   # ',
        '# # # ',
        '#  ## ',
        '#### #'],
    
    'R': [
        '##### ',
        '#   # ',
        '##### ',
        '#  #  ',
        '#   # '],

    'S': [
        '##### ',
        '#     ',
        '##### ',
        '    # ',
        '##### '],
    
    'T': [
        '##### ',
        '  #   ',
        '  #   ',
        '  #   ',
        '  #   '],

    'U': [
        '#   # ',
        '#   # ',
        '#   # ',
        '#   # ',
        '##### '],

    'V': [
        '#   # ',
        '#   # ',
        '#   # ',
        ' # #  ',
        '  #   '],

    'W': [
        '#   # ',
        '#   # ',
        '# # # ',
        '## ## ',
        '#   # '],
    
    'X': [
        '#   # ',
        ' # #  ',
        '  #   ',
        ' # #  ',
        '#   # '],
    
    'Y': [
        '#   # ',
        ' # #  ',
        '  #   ',
        '  #   ',
        '  #   '],
    
    'Z': [
        '##### ',
        '   #  ',
        '  #   ',
        ' #    ',
        '##### ']    
}

# Function to print the ASCII art for a phrase
def print_ascii_art(phrase):
    # Prepare the 5 lines for the ASCII art output
    lines = ['' for _ in range(5)]
    
    # Loop through each character in the phrase
    for char in phrase:
        # Get the corresponding ASCII art for the character
        if char.upper() in ascii_art_dict:
            art = ascii_art_dict[char.upper()]
            # Append each line of the character's ASCII art to the output lines
            for i in range(5):
                lines[i] += art[i] + '  '  # Add some spacing between letters
    
    # Print the lines
    for line in lines:
        print(line.center(shutil.get_terminal_size().columns))