
import random

def randomly_sample_and_filter_participants(
    participants: list,
    sample_size: int,
    min_age: int,
    max_age: int,
    min_height: int,
    max_height: int
):
    """Participants is a list of tuples, containing the age and height of each participant
    participants = [
                      {age: 25, height: 180},
                      {age: 30, height: 170},
                      {age: 35, height: 160},
    ]
    """

    # Get the indexes to sample
    indexes = random.sample(range(len(participants)), sample_size)

    # Get the sampled participants
    sampled_participants = []
    for i in indexes:
        sampled_participants.append(participants[i])

    # Remove participants that are outside the age range
    sampled_participants_age_filtered = []
    for participant in sampled_participants:
        if participant['age'] >= min_age and participant['age'] <= max_age:
            sampled_participants_age_filtered.append(participant)

    # Remove participants that are outside the height range
    sampled_participants_height_filtered = []
    for participant in sampled_participants_age_filtered:
        if participant['height'] >= min_height and participant['height'] <= max_height:
            sampled_participants_height_filtered.append(participant)

    return sampled_participants_height_filtered


def get_randomised_samples(participants: list, sample_size: int, num_samples: int):
    """Get randomised samples of participants"""
    samples = []
    for i in range(num_samples):
        sample = randomly_sample_and_filter_participants(participants, sample_size, 18, 65, 150, 200)
        samples.append(sample)
    return samples