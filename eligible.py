def isEligible(cls_id, confidence) :
    VEHICLE_IDS = {1,2,3,5,7}
    CONF_THRESHOLD = 0.5
    return cls_id in VEHICLE_IDS and confidence >= CONF_THRESHOLD