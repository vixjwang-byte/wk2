import requests

# Base URL
url = "https://rickandmortyapi.com/api/character"

# Request API data
response = requests.get(url)
data = response.json()

# Start HTML structure
html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Rick and Morty Characters</title>
</head>
<body>
"""



# Add character cards
for char in data["results"]:
    html_content += f"""
    <div>
        <h2>{char['name']}</h2>
        <ul>
            <li><strong>Status:</strong>{char['status']}</li>
            <li><strong>Species: </strong>{char['species']}</li>
            <li><strong>Origin:</strong>{char['origin']['name']}</li>
            <li><strong>Episode:</strong><a href={char['episode'][0]}>{char['episode'][0]}</a></li>
        </ul>
        <img src={char['image']} alt={char['name']}>
    </div>
    """
# End character cards


html_content += """
</body>
</html>
"""
# End HTML structure

# Write to HTML file
with open("rick_and_morty.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("HTML file created: rick_and_morty_strong.html")

