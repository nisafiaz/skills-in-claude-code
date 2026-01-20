# Creative Craft Ideas for Kids

This skill provides age and gender appropriate craft ideas and mental health activities for children aged 4-10 years. The activities are designed to promote creativity, fine motor skills, emotional development, and mental well-being.

## Features

- Age-appropriate craft suggestions based on 3 age groups: 4-5, 6-7, and 8-10 years
- Mental health activities that promote emotional intelligence and well-being
- Gender-neutral activities suitable for all children
- Detailed instructions with required materials and estimated time
- Educational benefits highlighted for each activity

## Parameters

- `childAge` (required): Age of the child (4-10)
- `childGender` (optional): Gender of the child (male, female, other, prefer-not-to-say)
- `activityType` (optional): Type of activity to suggest (craft, mental-health-activity, both) - defaults to "both"

## Examples

For a 6-year-old child requesting both craft and mental health activities:
```
{
  "childAge": 6,
  "childGender": "male",
  "activityType": "both"
}
```

For an 8-year-old child interested only in crafts:
```
{
  "childAge": 8,
  "activityType": "craft"
}
```

## Activity Categories

### Crafts
Age-appropriate hands-on activities that develop fine motor skills, creativity, and imagination.

### Mental Health Activities
Activities designed to promote emotional intelligence, mindfulness, and psychological well-being.

## Future Enhancements

- Integration with actual kindergarten and educational resource websites
- Expanded activity database with seasonal crafts
- Multi-language support
- Image previews for craft projects