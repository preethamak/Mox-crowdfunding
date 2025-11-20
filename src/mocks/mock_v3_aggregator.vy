
# @pragma 0.4.0

DECIMALS: immutable(uint8)
latestAnswer: public(int256)
latestTimestamp: public(uint256)
latestRound: public(uint80)  # Changed from uint256 to uint80

getAnswer: public(HashMap[uint80, int256])  # Changed key from uint256 to uint80
getTimestamp: public(HashMap[uint80, uint256])  # Changed key from uint256 to uint80
getStartedAt: public(HashMap[uint80, uint256])  # Changed key from uint256 to uint80

version: public(constant(uint256)) = 4

@deploy
def __init__(_decimals: uint8, _initialAnswer: int256):
    DECIMALS = _decimals
    self.updateAnswer(_initialAnswer)

@internal
def updateAnswer(_answer: int256):
    self.latestAnswer = _answer
    self.latestTimestamp = block.timestamp
    self.latestRound = self.latestRound + convert(1, uint80)  # Add explicit conversion
    self.getAnswer[self.latestRound] = _answer
    self.getTimestamp[self.latestRound] = block.timestamp
    self.getStartedAt[self.latestRound] = block.timestamp

@external
def updateRoundData(
    _roundId: uint80, _answer: int256, _timestamp: uint256, _startedAt: uint256  # Changed to uint80
):
    self.latestRound = _roundId
    self.latestAnswer = _answer
    self.latestTimestamp = _timestamp
    self.getAnswer[self.latestRound] = _answer
    self.getTimestamp[self.latestRound] = _timestamp
    self.getStartedAt[self.latestRound] = _startedAt

@external
@view
def getRoundData(
    _roundId: uint80,  # Changed from uint256 to uint80
) -> (uint80, int256, uint256, uint256, uint80):  # Changed return types to match interface
    return (
        _roundId,
        self.getAnswer[_roundId],
        self.getStartedAt[_roundId],
        self.getTimestamp[_roundId],
        _roundId,
    )

@external
@view
def latestRoundData() -> (uint80, int256, uint256, uint256, uint80):  # Changed to match interface
    return (
        self.latestRound,
        self.getAnswer[self.latestRound],
        self.getStartedAt[self.latestRound],
        self.getTimestamp[self.latestRound],
        self.latestRound,
    )

@external
@view
def decimals() -> uint8:
    return DECIMALS
