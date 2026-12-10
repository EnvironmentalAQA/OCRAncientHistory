"""Helpers for the H007 bank: OCR-style five-level grids and constructors.

X10(topic, question, points)                      Section A Q1, 10 marks (AO1 5, AO2 5)
SRC(topic, source, ref, passage, question, points) Section A Q2, 20 marks (AO1 5, AO3 15): passage paraphrased from an ancient writer
E30(topic, question, points)                      Section B essay, 30 marks (AO1 10, AO2 10, AO3 10)
Passages are paraphrases written for this site, labelled so, with the book and chapter of the original.
"""
from gen.model import Q, P

GRID = {10: [(5, 9, 10), (4, 7, 8), (3, 5, 6), (2, 3, 4), (1, 1, 2)],
        20: [(5, 17, 20), (4, 13, 16), (3, 9, 12), (2, 5, 8), (1, 1, 4)],
        30: [(5, 25, 30), (4, 19, 24), (3, 13, 18), (2, 7, 12), (1, 1, 6)]}
DESC = {
    10: ["Thorough, detailed and accurate knowledge, fully focused on the question; a well-developed explanation with a convincing, supported judgement.",
         "Detailed, accurate knowledge mostly focused on the question; a developed explanation with a supported judgement.",
         "Relevant knowledge, partly focused; some explanation and an attempted judgement.",
         "Limited knowledge; mainly description with little explanation.",
         "Very limited, general knowledge; little or no explanation."],
    20: ["Convincing interpretation and evaluation of the passage and other ancient sources in context (AO3), supported by precise knowledge (AO1); a well-substantiated conclusion.",
         "Good use of the passage and other sources with some evaluation of their reliability and purpose; a supported conclusion.",
         "Some use of the passage and other sources, mostly for content, with limited evaluation; a partly supported conclusion.",
         "Limited use of the passage, mainly paraphrase; little use of other sources.",
         "Very limited reference to the passage or sources; little relevant knowledge."],
    30: ["Thorough, detailed knowledge (AO1); sustained, convincing analysis and a well-substantiated judgement (AO2); a range of ancient sources used and evaluated in context to support the argument (AO3).",
         "Detailed knowledge; developed analysis and a supported judgement; good use of a range of sources with some evaluation.",
         "Relevant knowledge; some analysis and a partly supported judgement; sources used, mainly for content.",
         "Limited knowledge, mainly descriptive; limited judgement; few sources, little evaluation.",
         "Very limited knowledge; little or no judgement; sources barely used."],
}
_ids = {}


def levels(marks):
    return [f"Level {n} ({lo}–{hi}): {DESC[marks][5 - n]}" for n, lo, hi in GRID[marks]] + ["Note: 0 marks – no response or no response worthy of credit."]


def _content(points, ao):
    return [f"AO{p[0]}: {p[2:]}" if len(p) > 2 and p[0] in "123" and p[1] == " " else f"AO{ao}: {p}" for p in points]


def _id(topic, k):
    n = _ids.get((topic, k), 0) + 1
    _ids[(topic, k)] = n
    return f"{topic.upper()}-{k}{n}"


def X10(topic, question, points, d=3):
    return Q(_id(topic, "X"), topic, [P(question, 10, levels(10) + _content(points, "1"), d=d, lines=10)], kind="explain10")


def SRC(topic, source, ref, passage, question, points, d=3):
    intro = (f"Read the following passage. <i>Paraphrased for this site from {source}, {ref}.</i><br>{passage}")
    q = f"On the basis of this passage and other sources you have studied, {question}"
    return Q(_id(topic, "S"), topic, [P(q, 20, levels(20) + _content(points, "3"), d=d, lines=14)], intro=intro, kind="source20")


def E30(topic, question, points, d=4):
    q = (f"{question}<br>You must use and analyse the ancient sources you have studied as well as supporting your answer with knowledge of the "
         "historical period.")
    return Q(_id(topic, "E"), topic, [P(q, 30, levels(30) + _content(points, "2"), d=d, lines=20)], kind="essay30")
