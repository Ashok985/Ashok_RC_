class TestHomePage:

    def test_url(self, browser):
        driver =browser 
        driver.get("https://www.physiciansweekly.com/")
        assert "Physicians" in driver.title
