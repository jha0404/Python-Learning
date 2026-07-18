def result(db:dict):
    winnerName,winnerBid=None,None
    maxBid=0
    for id,userDetails in db.items():
        name=userDetails[0]
        bid=userDetails[1]
        if bid > maxBid:
            maxBid=bid
            winnerName=name
            winnerBid=bid
    return winnerName,winnerBid