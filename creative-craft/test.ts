import skill from './index';

// Test the skill with sample inputs
async function testSkill() {
  console.log('Testing the Creative Craft Skill...\n');

  // Test with a 6-year-old child
  const result = await skill.handler({
    childAge: 6,
    childGender: "male",
    activityType: "both",
    maxResults: 3
  });

  console.log(`Age Group: ${result.ageGroup}`);
  console.log(`Gender: ${result.gender}`);
  console.log(`Number of Activities: ${result.suggestedActivities.length}\n`);

  result.suggestedActivities.forEach((activity, index) => {
    console.log(`${index + 1}. ${activity.title}`);
    console.log(`   Description: ${activity.description}`);
    console.log(`   Difficulty: ${activity.difficulty}`);
    console.log(`   Time: ${activity.estimatedTime}`);
    console.log(`   Materials: ${activity.materials.join(', ')}`);
    console.log(`   Benefits: ${activity.benefits.join(', ')}\n`);
  });
}

// Run the test
testSkill().catch(console.error);