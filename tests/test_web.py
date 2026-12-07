from web.templatetags.diary_format import format_number


def test_format_number_czech():
    assert format_number(26.6, 1) == "26,6"
    assert format_number(1402, 0) == "1 402"
    assert format_number(None) == "–"


def test_diary_page_shows_baseline(client, player):
    html = client.get("/").content.decode()
    for text in ("26,6", "65,9", "59,8", "188", "13,2", "Volná hra", "Týmový trénink",
                 "Kicking Power", "ne rychlost míče", "FK Slavoj Vyšehrad"):
        assert text in html, text
    assert "skóre" not in html.lower()


def test_diary_page_empty(client, db):
    assert "Deník je zatím prázdný" in client.get("/").content.decode()
