trail_data = {
    #Trail of 10 falls
        "Trail_1": {
            "is_allowed_start": False,
            "connections": {
                "Trail_2": {"distance": 1, "trail_name": "Canyon Trail"},
                "Trail_11": {"distance": 1.3, "trail_name": "Canyon Trail"},
                "Trail_12": {"distance": 1, "trail_name": "Mapel River Trail"}
            }
        },
        "Trail_2": {
            "is_allowed_start": False,
            "connections": {
                "Trail_1": {"distance": 1, "trail_name": "Canyon Trail"},
                "Trail_3": {"distance": 0.4, "trail_name": "Canyon Trail"}
            }
        },
        "Trail_3": {
            "is_allowed_start": False,
            "connections": {
                "Trail_2": {"distance": 0.4, "trail_name": "Canyon Trail"},
                "Trail_4": {"distance": 0.3, "trail_name": "Canyon Trail"},
                "Trail_8": {"distance": 0.5, "trail_name": "Winter Trail"}
            }
        },
        "Trail_4": {
            "is_allowed_start": False,
            "connections": {
                "Trail_3": {"distance": 0.3, "trail_name": "Canyon Trail"},
                "Trail_5": {"distance": 1.1, "trail_name": "Canyon Trail"},
                "Trail_7": {"distance": 0.5, "trail_name": "Twin Falls Trail"}
            }
        },
        "Trail_5": {
            "is_allowed_start": True,
            "connections": {
                "Trail_4": {"distance": 1.1, "trail_name": "Canyon Trail"},
                "Trail_6": {"distance": 0.3, "trail_name": "Upper North Falls"},
                "Trail_7": {"distance": 0.8, "trail_name": "North Rim Trail"},
                "Trail_8": {"distance": 1, "trail_name": "Rim Trail"},
                "Trail_15": {"distance": 1.9, "trail_name": "Roemer's Meaodow Trail"},
                "Trail_18": {"distance": 3.1, "trail_name": "Perimeter Trail"}
            }
        },
        "Trail_6": {
            "is_allowed_start": False,
            "connections": {
                "Trail_5": {"distance": 0.3, "trail_name": "Upper North Falls"}
            }
        },
        "Trail_7": {
            "is_allowed_start": True,
            "connections": {
                "Trail_4": {"distance": 0.5, "trail_name": "Twin Falls Trail"},
                "Trail_5": {"distance": 0.8, "trail_name": "North Rim Trail"}
            }
        },
        "Trail_8": {
            "is_allowed_start": False,
            "connections": {
                "Trail_3": {"distance": 0.5, "trail_name": "Winter Trail"},
                "Trail_5": {"distance": 1, "trail_name": "Rim Trail"},
                "Trail_12": {"distance": 0.9, "trail_name": "Rim Trail"}
            }
        },
        "Trail_9": {
            "is_allowed_start": False,
            "connections": {
                "Trail_12": {"distance": 0.9, "trail_name": "Bike Path"},
                "Trail_9": {"distance": 1.6, "trail_name": "Bike Path"}
            }
        },
        "Trail_11": {
            "is_allowed_start": False,
            "connections": {
                "Trail_1": {"distance": 1.3, "trail_name": "Canyon Trail"},
                "Trail_12": {"distance": 0.3, "trail_name": "South Falls District"}
            }
        },
        "Trail_12": {
            "is_allowed_start": True,
            "connections": {
                "Trail_1": {"distance": 1, "trail_name": "Maple Ridge Trail"},
                "Trail_8": {"distance": 0.9, "trail_name": "Rim Trail"},
                "Trail_9": {"distance": 0.9, "trail_name": "Bike Path"},
                "Trail_11": {"distance": 0.3, "trail_name": "South Falls District"}, #find more exact later
                "Trail_13": {"distance": 0.5, "trail_name": "Bike Path"}
            }
        },
        "Trail_13": {
            "is_allowed_start": True,
            "connections": {
                "Trail_12": {"distance": 0.5, "trail_name": "Bike Path"},
                "Trail_15": {"distance": 0.6, "trail_name": "Rackett Ridge Conector Trail"},
                "Trail_29": {"distance": 0.5, "trail_name": "Nature Trail"}
            }
        },

    #Rest of trails
    
        "Trail_15": {
            "is_allowed_start": True,
            "connections": {
                "Trail_5": {"distance": 1.9, "trail_name": "Roemer's Meadow Trail"},
                "Trail_13": {"distance": 0.6, "trail_name": "Rackett Ridge Conector Trail"},
                "Trail_18": {"distance": 2.6, "trail_name": "Rackett Ridge Trail"}
            }
        },
        "Trail_18": {
            "is_allowed_start": False,
            "connections": {
                "Trail_5": {"distance": 3.1, "trail_name": "Roemer's Meadow Trail"},
                "Trail_15": {"distance": 2.6, "trail_name": "Rackett Ridge Trail"},
                "Trail_19":{"distance": 2.8, "trail_name": "Perimeter Trail"}
            }
        },
        "Trail_19":{
            "is_allowed_start": False,
            "connections":{
                "Trail_18":{"distance": 2.8, "trail_name": "Perimeter Trail"},
                "Trail_20": {"distance": 0.9, "trail_name": "Catamount Trail"},
                "Trail_21": {"distance": 1.1, "trail_name": "Buck Mountain Loop"},
                "Trail_25": {"distance": 2.7, "trail_name": "Buck Mountain Loop"}
            }
        },
        "Trail_20":{
            "is_allowed_start": False,
            "connections":{
                "Trail_19": {"distance": 0.9, "trail_name": "Catamount Trail"},
                "Trail_21": {"distance": 1.0, "trail_name": "Lost Creek Trail"},
                "Trail_33":{"distance": 4.6, "trail_name": "Catamount Trail"}
            }
        },
        "Trail_21":{
            "is_allowed_start": False,
            "connections":{
                "Trail_19": {"distance": 1.1, "trail_name": "Buck Mountain Trail"},
                "Trail_20":{"distance": 1.0, "trail_name": "Lost Creek Trail"},
                "Trail_22":{"distance": 0.9, "trail_name": "Buck Mountain Trail"}
            }
        },
        "Trail_22":{
            "is_allowed_start": False,
            "connections":{
                "Trail_21":{"distance": 0.9, "trail_name": "Buck Mountain Trail"},
                "Trail_23":{"distance":0.6, "trail_name": "Buck Mountain Trail"},
                "Trail_34":{"distance": 1.5, "trail_name": "Smith Creek Trail"}

            }
        },
        "Trail_23":{
            "is_allowed_start": False,
            "connections":{
                "Trail_22":{"distance":0.6, "trail_name": "Buck Mountain Trail"},
                "Trail_24":{"distance": 1.4, "trail_name": "Buck Mountain Trail"},
                "Trail_26":{"distance": 0.8, "trail_name": "Cutoff Trail"}

            }
        },

        "Trail_24":{
            "is_allowed_start": False,
            "connections":{
                "Trail_23":{"distance": 1.4, "trail_name": "Buck Mountain Trail"},
                "Trail_25":{"distance":0.1, "trail_name": "Buck Mountain Trail"},
                "Trail_26":{"distance": 1.2, "trail_name": "Howard Creek Trail"}

            }
        },
        "Trail_25":{
            "is_allowed_start": False,
            "connections":{
                "Trail_19":{"distance": 2.7, "trail_name": "Buck Mountain Trail"},
                "Trail_24":{"distance":0.1, "trail_name": "Buck Mountain Trail"},
                "Trail_28":{"distance": 0.7, "trail_name": "Howard Creek Loop"}

            }
        },
        "Trail_26":{
            "is_allowed_start": True,
            "connections":{
                "Trail_23":{"distance": 0.8, "trail_name": "Cutoff Trail"},
                "Trail_24":{"distance": 1.2, "trail_name": "Howard Creek Loop"}

            }
        },
        "Trail_27":{
            "is_allowed_start": True,
            "connections":{
                "Trail_28":{"distance": 0.9, "trail_name": "Howard Creek Trail"}

            }
        },
        "Trail_28":{
            "is_allowed_start": False,
            "connections":{
                "Trail_25":{"distance": 0.7, "trail_name": "Howard Creek Loop"},
                "Trail_27":{"distance": 0.9, "trail_name": "Howard Creek Trail"},
                "Trail_29":{"distance": 0.4, "trail_name": "214 Trail"},
            }
        },
        "Trail_29":{
            "is_allowed_start": False,
            "connections":{
                "Trail_13": {"distance": 0.5, "trail_name": "Nature Trail"},
                "Trail_28":{"distance": 0.4, "trail_name": "214 Trail"},
                "Trail_30":{"distance": 0.6, "trail_name": "214 Trail"}

            }
        },
        "Trail_30":{
            "is_allowed_start": False,
            "connections":{
                "Trail_29":{"distance": 0.6, "trail_name": "214 Trail"},
                "Trail_31":{"distance": 0.8, "trail_name": "214 Trail"},
                "Trail_35":{"distance": 0.6, "trail_name": "Smith Creek Trail"}

            }
        },
        "Trail_31":{
            "is_allowed_start": True,
            "connections":{
                "Trail_30":{"distance": 0.8, "trail_name": "214 Trail"},
                "Trail_32":{"distance": 1.3, "trail_name": "Newt Loop"}

            }
        },     
        "Trail_32":{
            "is_allowed_start": False,
            "connections":{
                "Trail_31":{"distance": 1.3, "trail_name": "Newt Loop"},
                "Trail_33":{"distance": 0.1, "trail_name": "Rabbit Hole Trail"},
                "Trail_35":{"distance": 0.7, "trail_name": "Rabbit Hole Trail"},


            }
        },
        "Trail_33":{
            "is_allowed_start": False,
            "connections":{
                "Trail_20":{"distance": 4.6, "trail_name": "Catamount Trail"},
                "Trail_32":{"distance": 0.1, "trail_name": "Rabbit Hole Trail"}

            }
        },
        "Trail_34":{
            "is_allowed_start": True,
            "connections":{
                "Trail_22":{"distance": 1.5, "trail_name": "Smith Creek Trail"},
                "Trail_35":{"distance": 1.3, "trail_name": "Smith Creek Trail"}

            }
        },
        "Trail_35":{
            "is_allowed_start": False,
            "connections":{
                "Trail_30":{"distance": 0.6, "trail_name": "Rabbit Hole Trail"},
                "Trail_32":{"distance": 0.7, "trail_name": "Rabbit Hole Trail"},
                "Trail_34":{"distance": 1.3, "trail_name": "Smith Creek Trail"},

            }
        }
    }
