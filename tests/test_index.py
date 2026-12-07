def test_empty_database(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Наши залы" in response.text


def test_hall_with_tables_and_total_seats(client, add_hall):
    add_hall("Веранда", [(6, 2), (7, 4), (8, 4)], "Летняя веранда")

    page = client.get("/").text

    assert "Веранда" in page
    assert "Летняя веранда" in page
    assert "Всего мест: 10" in page
    assert "№6" in page and "№8" in page


def test_tables_sorted_by_number(client, add_hall):
    add_hall("Основной зал", [(3, 4), (1, 2), (2, 2)])

    page = client.get("/").text

    assert page.index("№1") < page.index("№2") < page.index("№3")


def test_halls_in_creation_order(client, add_hall):
    add_hall("Первый", [(1, 2)])
    add_hall("Второй", [(2, 2)])

    page = client.get("/").text

    assert page.index("Первый") < page.index("Второй")


def test_hall_without_tables(client, add_hall):
    add_hall("Пустой зал", [])

    page = client.get("/").text

    assert "Пустой зал" in page
    assert "Всего мест: 0" in page
