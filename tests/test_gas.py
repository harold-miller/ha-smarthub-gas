"""Tests for gas service support."""
import pytest
from custom_components.smarthub.api import SmartHubAPI
from custom_components.smarthub.const import GAS_SERVICE, ELECTRIC_SERVICE


@pytest.fixture
def api_instance():
    return SmartHubAPI(email="t@example.com", password="p", account_id="1", timezone="UTC",
                       mfa_totp="", host="test.smarthub.coop")


def _entry(services, svc_desc, industries):
    return {
        "inactive": False,
        "services": services,
        "serviceToServiceDescription": svc_desc,
        "serviceToProviders": {s: ["PROV"] for s in services},
        "providerToDescription": {"PROV": "Gas Co"},
        "serviceLocationToIndustries": {"LOC": industries},
        "serviceLocationToUserDataServiceLocationSummaries": {
            "LOC": [{"services": services, "description": "HOME"}]
        },
    }


def test_gas_only_location(api_instance):
    locs = api_instance.parse_locations([_entry(["GAS"], {"GAS": "Natural Gas Service"}, ["GAS"])])
    assert len(locs) == 1
    assert locs[0].service == GAS_SERVICE
    assert locs[0].industry == "GAS"
    assert locs[0].description == "HOME"


def test_gas_from_industry_only(api_instance):
    locs = api_instance.parse_locations([_entry(["XYZ"], {"XYZ": "Utility"}, ["NATURAL_GAS"])])
    assert [(l.service, l.industry) for l in locs] == [(GAS_SERVICE, "NATURAL_GAS")]


def test_electric_and_gas(api_instance):
    locs = api_instance.parse_locations([_entry(["ELEC", "NGAS"], {"ELEC": "Electric Service", "NGAS": "Gas Service"}, ["ELECTRIC", "GAS"])])
    assert sorted(l.service for l in locs) == [ELECTRIC_SERVICE, GAS_SERVICE]


def test_parse_gas_usage(api_instance):
    data = {"status": "COMPLETE", "data": {"GAS": [{
        "type": "USAGE", "unitOfMeasure": "CCF",
        "meters": [{"seriesId": "M1", "flowDirection": "FORWARD"}],
        "series": [{"name": "M1", "data": [{"x": 1765756800000, "y": 1.5}, {"x": 1765760400000, "y": 0.5}]}],
    }]}}
    parsed = api_instance.parse_usage(data, "GAS")
    assert [r["consumption"] for r in parsed["USAGE"]] == [1.5, 0.5]
    assert parsed["response_info"]["industries_in_response"] == ["GAS"]
    assert parsed["response_info"]["entries"][0]["unitOfMeasure"] == "CCF"
