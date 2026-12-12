def decide(event):
    # Add the occupied-route check here.
    if  event['route_occupied'] is True:
          return  {"action": "HOLD", "reason": "OCCUPIED"}

    return {"action": "MOVE", "reason": "CLEAR"}
