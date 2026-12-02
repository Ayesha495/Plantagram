"""Smoke tests for the current plant endpoints (folded into a ViewSet in S03)."""

import pytest
from django.urls import reverse

from plants.models import Plant

pytestmark = pytest.mark.django_db


@pytest.fixture
def plants():
    common = {
        "description": "A plant.",
        "water_frequency_days": 7,
        "temperature_min": 10,
        "temperature_max": 30,
    }
    rose = Plant.objects.create(
        name="Rose", name_urdu="گلاب", category="Flowering", sunlight="Full Sun", **common
    )
    aloe = Plant.objects.create(name="Aloe Vera", category="Succulent", sunlight="Full Sun", **common)
    return rose, aloe


def test_list_is_public_and_paginated(api_client, plants):
    res = api_client.get(reverse("plant-list"))
    assert res.status_code == 200
    assert res.data["count"] == 2
    assert [p["name"] for p in res.data["results"]] == ["Aloe Vera", "Rose"]


def test_detail_and_404(api_client, plants):
    rose, _ = plants
    assert api_client.get(reverse("plant-detail", args=[rose.id])).data["name"] == "Rose"
    assert api_client.get(reverse("plant-detail", args=[999999])).status_code == 404


def test_search_english_and_urdu(api_client, plants):
    assert api_client.get(reverse("plant-search"), {"q": "aloe"}).data["count"] == 1
    assert api_client.get(reverse("plant-search"), {"q": "گلاب"}).data["results"][0]["name"] == "Rose"
    assert api_client.get(reverse("plant-search")).status_code == 400


def test_filter_by_category(api_client, plants):
    assert api_client.get(reverse("plant-filter"), {"category": "Succulent"}).data["count"] == 1
    assert api_client.get(reverse("plant-filter"), {"category": "Fern"}).data["results"] == []
    assert api_client.get(reverse("plant-filter")).status_code == 400


def test_categories(api_client, plants):
    res = api_client.get(reverse("plant-categories"))
    assert {c["category"]: c["count"] for c in res.data["categories"]} == {"Flowering": 1, "Succulent": 1}
