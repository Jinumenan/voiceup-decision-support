
# ml/training/dataset_templates.py

TEMPLATES = [
    # ROAD
    ("road", "infrastructure_gap", 2, [
        "We need a proper road connection in our area",
        "There is no proper road facility in our locality",
        "Our area does not have a usable road for vehicles",
        "Please provide a new road connection for our street"
    ]),
    ("road", "post_implementation_failure", 2, [
        "The road was repaired recently but it is damaged again",
        "The new road surface is breaking within a short time",
        "Road work was done but it is uneven and unsafe now",
        "Repair work looks incomplete and the road is still hard to use"
    ]),
    ("road", "recurring_seasonal", 2, [
        "This road floods during monsoon and becomes difficult",
        "During rain, the road gets damaged repeatedly",
        "Water stagnation damages this road in rainy season",
        "Every year in rain, this road becomes a problem"
    ]),
    ("road", "access_mobility", 1, [
        "Vehicles cannot pass because the road is blocked",
        "Ambulance access is difficult due to road condition",
        "Children cannot safely walk to school using this road",
        "Access is affected and people cannot reach easily"
    ]),

    # GARBAGE
    ("garbage", "missed_collection", 3, [
        "Garbage was not collected this week in our street",
        "Waste collection did not happen on the scheduled day",
        "Garbage pickup was missed and waste is piling up",
        "Collection is delayed and bins are overflowing"
    ]),
    ("garbage", "recurring_garbage_point", 2, [
        "People dump garbage here regularly and it is becoming a hotspot",
        "This place has become a common dumping area",
        "Garbage is repeatedly dumped in the same location",
        "There is continuous dumping in this area"
    ]),
    ("garbage", "health_risk", 1, [
        "Garbage causes bad smell and mosquito breeding",
        "Children are affected due to insects and waste here",
        "Waste is rotting and may spread diseases",
        "There are rats and mosquitoes due to waste accumulation"
    ]),
    ("garbage", "access_mobility", 1, [
        "Garbage blocks the road and vehicles cannot pass",
        "Pedestrians cannot walk because waste is spread",
        "Waste is blocking access and movement is affected",
        "The street is partially blocked because of garbage"
    ]),
]
