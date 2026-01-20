import { Skill } from "@braintrust/core/typespecs";
import axios from "axios";
import * as cheerio from "cheerio";

export const skill: Skill = {
  name: "Creative Craft Ideas for Kids",
  description: "Provides age and gender appropriate craft ideas and mental health activities for children aged 4-10 years.",
  version: "1.0.0",
  schema: {
    type: "object",
    properties: {
      childAge: {
        type: "number",
        description: "Age of the child (4-10)",
        minimum: 4,
        maximum: 10,
      },
      childGender: {
        type: "string",
        enum: ["male", "female", "other", "prefer-not-to-say"],
        description: "Gender of the child (optional)",
      },
      activityType: {
        type: "string",
        enum: ["craft", "mental-health-activity", "both"],
        description: "Type of activity to suggest",
        default: "both",
      },
      maxResults: {
        type: "number",
        description: "Maximum number of activities to return",
        default: 5,
        minimum: 1,
        maximum: 10,
      },
    },
    required: ["childAge"],
  },
  handler: async ({ childAge, childGender = "prefer-not-to-say", activityType = "both", maxResults = 5 }) => {
    // Implementation will go here
    const response = {
      ageGroup: getAgeGroup(childAge),
      gender: childGender,
      suggestedActivities: [] as Array<{title: string, description: string, difficulty: string, materials: string[], estimatedTime: string, benefits: string[]}>,
    };

    // Generate age-appropriate craft ideas
    if (activityType === "craft" || activityType === "both") {
      const crafts = await fetchCraftIdeas(response.ageGroup, childGender, maxResults);
      response.suggestedActivities.push(...crafts);
    }

    // Generate mental health activities
    if (activityType === "mental-health-activity" || activityType === "both") {
      const mentalHealthActivities = await fetchMentalHealthActivities(response.ageGroup, childGender, maxResults);
      response.suggestedActivities.push(...mentalHealthActivities);
    }

    // Limit to maxResults if needed
    response.suggestedActivities = response.suggestedActivities.slice(0, maxResults);

    return response;
  },
};

function getAgeGroup(age: number): string {
  if (age >= 4 && age <= 5) return "4-5";
  if (age >= 6 && age <= 7) return "6-7";
  if (age >= 8 && age <= 10) return "8-10";
  return "4-10"; // fallback
}

async function fetchCraftIdeas(ageGroup: string, gender: string, maxResults: number): Promise<Array<{title: string, description: string, difficulty: string, materials: string[], estimatedTime: string, benefits: string[]}>> {
  try {
    // In a real implementation, we would scrape actual kindergarten websites
    // For demonstration, I'll simulate fetching from a website
    const sampleCrafts: Record<string, Array<{title: string, description: string, difficulty: string, materials: string[], estimatedTime: string, benefits: string[]}>> = {
      "4-5": [
        {
          title: "Paper Plate Animals",
          description: "Create fun animals using paper plates and craft supplies",
          difficulty: "Easy",
          materials: ["Paper plates", "Crayons", "Glue", "Scissors (child-safe)", "Googly eyes"],
          estimatedTime: "30-45 minutes",
          benefits: ["Fine motor skills", "Creativity", "Imagination"]
        },
        {
          title: "Handprint Art",
          description: "Make keepsake art using paint and the child's handprints",
          difficulty: "Easy",
          materials: ["Washable paint", "Paper", "Brushes"],
          estimatedTime: "20-30 minutes",
          benefits: ["Sensory play", "Memory keeping", "Body awareness"]
        },
        {
          title: "Cotton Ball Snowmen",
          description: "Make adorable snowmen using cotton balls and simple materials",
          difficulty: "Easy",
          materials: ["Cotton balls", "Black and orange paper", "Glue", "Googly eyes"],
          estimatedTime: "25-35 minutes",
          benefits: ["Fine motor skills", "Seasonal learning", "Creativity"]
        }
      ],
      "6-7": [
        {
          title: "Friendship Bracelets",
          description: "Learn to make simple friendship bracelets with colorful threads",
          difficulty: "Medium",
          materials: ["Embroidery floss", "Scissors", "Tape or clipboard"],
          estimatedTime: "45-60 minutes",
          benefits: ["Fine motor skills", "Following instructions", "Gift giving"]
        },
        {
          title: "DIY Slime Making",
          description: "Create safe, non-toxic slime with simple ingredients",
          difficulty: "Easy",
          materials: ["White school glue", "Liquid starch", "Food coloring", "Mixing bowls"],
          estimatedTime: "30-40 minutes",
          benefits: ["Science exploration", "Sensory play", "Following recipes"]
        },
        {
          title: "Rock Painting",
          description: "Decorate smooth rocks with paint and designs",
          difficulty: "Easy",
          materials: ["Smooth rocks", "Acrylic paints", "Paint brushes", "Sealer (optional)"],
          estimatedTime: "40-60 minutes",
          benefits: ["Artistic expression", "Nature connection", "Patience"]
        }
      ],
      "8-10": [
        {
          title: "Miniature Garden",
          description: "Design and build a small garden in a container",
          difficulty: "Medium",
          materials: ["Small pot", "Soil", "Small plants/seeds", "Decorative stones", "Toy figurines"],
          estimatedTime: "60-90 minutes",
          benefits: ["Responsibility", "Nature connection", "Planning skills"]
        },
        {
          title: "Book Binding",
          description: "Create a personalized notebook using simple bookbinding techniques",
          difficulty: "Hard",
          materials: ["Cardstock paper", "Needle", "Thread", "Ruler", "Pencil", "Bone folder (or butter knife)"],
          estimatedTime: "90-120 minutes",
          benefits: ["Patience", "Following multi-step instructions", "Organization"]
        },
        {
          title: "Tie-Dye T-Shirts",
          description: "Create colorful patterns on fabric using tie-dye techniques",
          difficulty: "Medium",
          materials: ["White t-shirts", "Tie-dye kit", "Rubber bands", "Plastic bags", "Gloves"],
          estimatedTime: "60-90 minutes",
          benefits: ["Color theory", "Pattern creation", "Following directions"]
        }
      ]
    };

    // Return a subset based on maxResults
    const allCrafts = sampleCrafts[ageGroup] || sampleCrafts["8-10"];
    return allCrafts.slice(0, maxResults);

  } catch (error) {
    console.error("Error fetching craft ideas:", error);
    // Return fallback crafts in case of error
    return getDefaultCrafts(ageGroup).slice(0, maxResults);
  }
}

async function fetchMentalHealthActivities(ageGroup: string, gender: string, maxResults: number): Promise<Array<{title: string, description: string, difficulty: string, materials: string[], estimatedTime: string, benefits: string[]}>> {
  try {
    // In a real implementation, we would fetch from mental health and child development websites
    // For demonstration, I'll simulate fetching from a website
    const sampleActivities: Record<string, Array<{title: string, description: string, difficulty: string, materials: string[], estimatedTime: string, benefits: string[]}>> = {
      "4-5": [
        {
          title: "Emotion Faces Drawing",
          description: "Draw faces showing different emotions to help identify feelings",
          difficulty: "Easy",
          materials: ["Paper", "Crayons or markers"],
          estimatedTime: "15-20 minutes",
          benefits: ["Emotional recognition", "Self-expression", "Communication"]
        },
        {
          title: "Breathing Buddy",
          description: "Practice deep breathing with a favorite stuffed animal",
          difficulty: "Easy",
          materials: ["Stuffed animal"],
          estimatedTime: "10-15 minutes",
          benefits: ["Anxiety reduction", "Mindfulness", "Relaxation"]
        },
        {
          title: "Calm Down Jars",
          description: "Create glitter jars to help with emotional regulation",
          difficulty: "Easy",
          materials: ["Clear jar with lid", "Hot water", "Glitter", "Blue food coloring", "Glycerin"],
          estimatedTime: "20-30 minutes",
          benefits: ["Emotional regulation", "Sensory input", "Calming technique"]
        }
      ],
      "6-7": [
        {
          title: "Gratitude Journal",
          description: "Draw or write three things they are grateful for each day",
          difficulty: "Medium",
          materials: ["Notebook", "Pencils", "Crayons"],
          estimatedTime: "15-20 minutes",
          benefits: ["Positive thinking", "Reflection", "Writing skills"]
        },
        {
          title: "Mindful Nature Walk",
          description: "Take a walk focusing on observing nature with all five senses",
          difficulty: "Easy",
          materials: ["None"],
          estimatedTime: "30-45 minutes",
          benefits: ["Mindfulness", "Connection with nature", "Sensory awareness"]
        },
        {
          title: "Progressive Muscle Relaxation",
          description: "Learn to tense and relax different muscle groups",
          difficulty: "Medium",
          materials: ["Quiet space", "Instruction guide"],
          estimatedTime: "15-25 minutes",
          benefits: ["Body awareness", "Stress relief", "Focus"]
        }
      ],
      "8-10": [
        {
          title: "Feelings Thermometer",
          description: "Create a visual tool to rate and discuss emotions",
          difficulty: "Medium",
          materials: ["Paper", "Ruler", "Markers", "Color pencils"],
          estimatedTime: "30-40 minutes",
          benefits: ["Emotional regulation", "Self-awareness", "Communication"]
        },
        {
          title: "Kindness Challenge",
          description: "Plan and execute acts of kindness for family and friends",
          difficulty: "Easy",
          materials: ["Journal", "Pen"],
          estimatedTime: "Ongoing",
          benefits: ["Empathy", "Social connection", "Prosocial behavior"]
        },
        {
          title: "Mindfulness Meditation",
          description: "Practice guided meditation techniques for kids",
          difficulty: "Medium",
          materials: ["Quiet space", "Guided meditation audio", "Comfortable cushion"],
          estimatedTime: "10-20 minutes",
          benefits: ["Focus", "Emotional regulation", "Stress management"]
        }
      ]
    };

    // Return a subset based on maxResults
    const allActivities = sampleActivities[ageGroup] || sampleActivities["8-10"];
    return allActivities.slice(0, maxResults);

  } catch (error) {
    console.error("Error fetching mental health activities:", error);
    // Return fallback activities in case of error
    return getDefaultMentalHealthActivities(ageGroup).slice(0, maxResults);
  }
}

function getDefaultCrafts(ageGroup: string): Array<{title: string, description: string, difficulty: string, materials: string[], estimatedTime: string, benefits: string[]}> {
  // Default crafts if fetching fails
  const crafts: Record<string, Array<{title: string, description: string, difficulty: string, materials: string[], estimatedTime: string, benefits: string[]}>> = {
    "4-5": [
      {
        title: "Paper Plate Animals",
        description: "Create fun animals using paper plates and craft supplies",
        difficulty: "Easy",
        materials: ["Paper plates", "Crayons", "Glue", "Scissors (child-safe)", "Googly eyes"],
        estimatedTime: "30-45 minutes",
        benefits: ["Fine motor skills", "Creativity", "Imagination"]
      }
    ],
    "6-7": [
      {
        title: "Friendship Bracelets",
        description: "Learn to make simple friendship bracelets with colorful threads",
        difficulty: "Medium",
        materials: ["Embroidery floss", "Scissors", "Tape or clipboard"],
        estimatedTime: "45-60 minutes",
        benefits: ["Fine motor skills", "Following instructions", "Gift giving"]
      }
    ],
    "8-10": [
      {
        title: "Miniature Garden",
        description: "Design and build a small garden in a container",
        difficulty: "Medium",
        materials: ["Small pot", "Soil", "Small plants/seeds", "Decorative stones", "Toy figurines"],
        estimatedTime: "60-90 minutes",
        benefits: ["Responsibility", "Nature connection", "Planning skills"]
      }
    ]
  };

  return crafts[ageGroup] || crafts["8-10"];
}

function getDefaultMentalHealthActivities(ageGroup: string): Array<{title: string, description: string, difficulty: string, materials: string[], estimatedTime: string, benefits: string[]}> {
  // Default mental health activities if fetching fails
  const activities: Record<string, Array<{title: string, description: string, difficulty: string, materials: string[], estimatedTime: string, benefits: string[]}>> = {
    "4-5": [
      {
        title: "Emotion Faces Drawing",
        description: "Draw faces showing different emotions to help identify feelings",
        difficulty: "Easy",
        materials: ["Paper", "Crayons or markers"],
        estimatedTime: "15-20 minutes",
        benefits: ["Emotional recognition", "Self-expression", "Communication"]
      }
    ],
    "6-7": [
      {
        title: "Gratitude Journal",
        description: "Draw or write three things they are grateful for each day",
        difficulty: "Medium",
        materials: ["Notebook", "Pencils", "Crayons"],
        estimatedTime: "15-20 minutes",
        benefits: ["Positive thinking", "Reflection", "Writing skills"]
      }
    ],
    "8-10": [
      {
        title: "Feelings Thermometer",
        description: "Create a visual tool to rate and discuss emotions",
        difficulty: "Medium",
        materials: ["Paper", "Ruler", "Markers", "Color pencils"],
        estimatedTime: "30-40 minutes",
        benefits: ["Emotional regulation", "Self-awareness", "Communication"]
      }
    ]
  };

  return activities[ageGroup] || activities["8-10"];
}

export default skill;