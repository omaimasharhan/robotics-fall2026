# mission_1 explanations

## necessity

The selected data is necessary and proportionate to the assistance purpose because it meets all the privacy requirements, and the privacy risk score is only 1. One type of data we deliberately excluded was raw video storage because it was not necessary to complete the task and could raise privacy concerns. We also limited event data retention to less than 24 hours to avoid keeping information longer than necessary. 

## lifecycle

First, it collects event features rather than identifiable raw video. Then the information is processed locally on the robot. After that the event is recorded in the logs without including personal identifiers. The information is kept for up to 23 hours and can only be accessed by authorized users. Lastly once the information is no longer needed it can be deleted through the user-accessible deletion feature. 

## tradeoff

All eight privacy requirements passed, and the privacy risk score was 1 which is very low. However, one privacy failure that the checks do not cover is if an unauthorized person gains access to an authorized users account. This could lead to private event logs being accessed or personal information being exposed without permission. 
