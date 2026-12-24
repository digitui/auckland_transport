# 🚍🚆⛴️ Auckland Transport custom Integration for Home Assistant

Custom component for Home Assistant which uses the [Auckland Transport API](https://dev-portal.at.govt.nz/) 
- Monitor real-time bus, train, and ferry departure times.
- Display the next trip as a sensor.
- Access detailed upcoming trips via attributes.

## Installation
### Home Assistant Marketplace (recommended)

1. [![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=SeitzDaniel&repository=auckland_transport&category=integration)
2. Select **Install**.
3. Follow the prompts to complete the installation. If prompted, restart Home Assistant.

## Configuration

### 1. Sign up for API key
* Go [here](https://dev-portal.at.govt.nz/) to sign up for a free API key.

### 2. Setup your first stop
* Enter your API key and Submit.

<img width="572" height="310" alt="image" src="https://github.com/user-attachments/assets/4401f4bf-e59e-4264-a29b-e993d3c1d574" />


* You can can filter and search for your stop.

<img width="568" height="480" alt="image" src="https://github.com/user-attachments/assets/9c6d334a-3c96-45c8-b0ab-55a64261707c" />


## Device/Sensor/Attributes

#### Each stop is setup as a device.
* With multiple sensors and attributes

<img width="1325" height="618" alt="image" src="https://github.com/user-attachments/assets/c1361b8b-2783-4318-806f-c1625569ff87" />


## ⚙️ Additional Settings

Additional settings can be configured for each device.

<img width="598" height="679" alt="image" src="https://github.com/user-attachments/assets/67c9a75b-97ec-4e22-a6a0-66a56691fc9e" />



### Limiting API calls with live update times

By default live data is requested every minute, all day (about 10,080 calls a week). To cut that down, open a stop's settings and set:

* **Live update times** - one or more local 24-hour times, such as `07:00-09:00` and `16:00-18:00`. Leave empty for all day.
* **Live update days** - for example Monday to Friday.

Those two times on weekdays use about 1,200 live calls a week. Outside them:

* Departures still show from the timetable. The card says "timetable only".
* The service alerts and disruption entities are `unknown`, because cancellations and alerts come from the live feed.
* A few small calls remain: one timetable download per stop per day, and a timetable version check every 6 hours.

Times are set per stop. Stops with the same API key share each live call, so calls are made whenever at least one stop is inside its times.

The `auckland_transport.refresh` action fetches live data once at any time, for example from a dashboard button.

## Custom Card

To visualize your stops, a custom card is included.

<img width="837" height="766" alt="image" src="https://github.com/user-attachments/assets/6f58db0f-fe1d-4754-bb9c-3ffec736eeb7" />



## License

MIT © [Daniel Seitz](https://github.com/SeitzDaniel)




