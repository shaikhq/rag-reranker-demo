"""
Generate the sample PDF used in the demo.

The content is a small General Knowledge Quick Facts document.
Each section is written so that vector search picks a topically
similar chunk that does NOT actually answer the question, while
the cross-encoder re-ranker correctly promotes the chunk that
contains the answer.

The pattern in each section:
  - One chunk introduces the topic with vocabulary that strongly
    overlaps the query (e.g., the query's noun phrase).
  - One chunk contains the actual factual answer, often using a
    synonym or different phrasing for the query's keywords.
  - One filler chunk discusses a related but different aspect.

Section headings are kept short (under 20 characters with a
terminating period) so the notebook's sentence-window chunker
filters them out and the resulting chunks line up with paragraph
boundaries.
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from pathlib import Path


def build_pdf(output_path: str) -> None:
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        leftMargin=0.75 * inch,
        rightMargin=0.75 * inch,
        topMargin=0.75 * inch,
        bottomMargin=0.75 * inch,
    )

    styles = getSampleStyleSheet()
    body = ParagraphStyle("Body", parent=styles["Normal"], fontSize=11, leading=15, spaceAfter=10)
    heading = ParagraphStyle("Heading", parent=styles["Heading2"], fontSize=13, leading=16, spaceAfter=8, spaceBefore=12)
    title = ParagraphStyle("Title", parent=styles["Title"], fontSize=18, leading=22, spaceAfter=18)

    s = []
    s.append(Paragraph("Quick Facts.", title))

    # ---- Section 1: World War II ----
    # Q: When did World War II end?
    # vector picks the "deadliest conflict" intro chunk; the answer is the
    # surrender-on-Sept-2-1945 chunk.
    s.append(Paragraph("World War.", heading))
    s.append(Paragraph(
        "World War II was the deadliest conflict in human history. It "
        "involved more than thirty countries on six continents. The war "
        "began in 1939 with the invasion of Poland and reshaped the "
        "political map of the world.",
        body,
    ))
    s.append(Paragraph(
        "Japan surrendered on the second of September, 1945, formally "
        "ending the conflict that had begun six years earlier. The "
        "surrender was signed aboard the USS Missouri in Tokyo Bay. "
        "This date marks the close of the largest war ever fought.",
        body,
    ))
    s.append(Paragraph(
        "The aftermath of the conflict led to the founding of the United "
        "Nations and the start of the Cold War. Europe spent decades "
        "rebuilding cities, economies, and political institutions. Many "
        "of today's borders were drawn during the years that followed.",
        body,
    ))

    # ---- Section 2: Great Wall ----
    # Q: Where is the Great Wall located?
    # vector picks the "draws millions of tourists" chunk (matches "Great Wall");
    # the answer is the chunk describing the wall stretching across northern China.
    s.append(Paragraph("Great Wall.", heading))
    s.append(Paragraph(
        "The Great Wall draws millions of tourists each year. Visitors "
        "come to walk along restored sections and climb the watchtowers "
        "for panoramic views. It is one of the most photographed "
        "landmarks in the world.",
        body,
    ))
    s.append(Paragraph(
        "Stretching across northern China from the east coast to the "
        "western desert, the wall was built and rebuilt over many "
        "dynasties. Some sections date back more than two thousand years. "
        "Each dynasty added or repaired its own portions.",
        body,
    ))
    s.append(Paragraph(
        "Construction of the Great Wall used local materials such as "
        "stone, brick, and packed earth. The total length is estimated "
        "at over thirteen thousand miles. Watchtowers were placed at "
        "regular intervals so signals could pass quickly along the line.",
        body,
    ))

    s.append(PageBreak())

    # ---- Section 3: Brazil ----
    # Q: What language is spoken in Brazil?
    # vector picks the "largest country with hundreds of millions of speakers"
    # chunk; the answer says most Brazilians speak Portuguese.
    s.append(Paragraph("Brazil.", heading))
    s.append(Paragraph(
        "Brazil is the largest country in South America with hundreds of "
        "millions of speakers across many regions. The language situation "
        "in Brazil is unique compared to its Spanish-speaking neighbors. "
        "Brazil also has a diverse range of indigenous languages spoken "
        "in remote areas.",
        body,
    ))
    s.append(Paragraph(
        "Most Brazilians speak Portuguese, a legacy of the country's "
        "colonization by Portugal beginning in the year 1500. Native "
        "and immigrant communities have added their own influences over "
        "the centuries. The accent and slang vary widely from region "
        "to region.",
        body,
    ))
    s.append(Paragraph(
        "Brazil's economy and culture have grown rapidly in the past "
        "century. Major exports include coffee, soy beans, and minerals. "
        "The country is also known worldwide for its music, football, "
        "and annual carnival celebrations.",
        body,
    ))

    # ---- Section 4: Romeo and Juliet ----
    # Q: Who wrote the play Romeo and Juliet?
    # vector picks chunks dense with "Romeo and Juliet"; the answer says
    # William Shakespeare composed the play in the mid 1590s.
    s.append(Paragraph("R and J.", heading))
    s.append(Paragraph(
        "Romeo and Juliet is one of the most famous love stories ever "
        "written. It has been adapted countless times for stage and "
        "screen, including operas, ballets, and modern film versions. "
        "Its themes of young love and family conflict still resonate "
        "with audiences today.",
        body,
    ))
    s.append(Paragraph(
        "William Shakespeare composed the play in the mid 1590s. It "
        "remains a popular choice for high school English classes and "
        "theater festivals around the world. The play is one of his "
        "earliest tragedies.",
        body,
    ))
    s.append(Paragraph(
        "Romeo and Juliet is set in the Italian city of Verona and tells "
        "the story of two young lovers from feuding families. The play "
        "has been performed continuously for more than four hundred "
        "years. Verona itself has become a popular destination for "
        "literary tourists drawn by the setting.",
        body,
    ))

    doc.build(s)


if __name__ == "__main__":
    out = Path(__file__).parent.parent / "data" / "quick_facts.pdf"
    out.parent.mkdir(parents=True, exist_ok=True)
    build_pdf(str(out))
    print(f"Wrote {out}")
