# Name formatter
def format_name(name: str) -> tuple[str, str]:
    words = name.strip().split()
    
    formatted_words = [word.capitalize() for word in words]
    full_name = " ".join(formatted_words)
    
    initials = ".".join(word[0] for word in formatted_words) + "." if formatted_words else ""
    
    return (full_name, initials)

result = format_name("  muhammad   ali  khan  ")
print(result)  