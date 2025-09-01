import numpy as np
from scipy.stats import chi2_contingency, fisher_exact, chi2


def calculation(gene_count, gene_terms, total_input_gene_len, intersection_counts):
    """
    Perform statistical tests based on the following conditions:
    (1) n > 40, T ≥ 5, use the basic formula of the chi-square test.
    (2) n > 40, 1 ≤ T < 5, use the corrected formula for the chi-square test.
    (3) n < 40, T < 1, use Fisher's exact test.

    :param gene_count: Total number of unique genes (after deduplication)
    :param gene_terms: A list of "12 major-terms" , Contains the number of each gene set
    :param total_input_gene_len: Total number of input gene list
    :param intersection_counts: Counts of intersections between input genes and each gene set
    """
    # if len(intersection_counts) != len(gene_terms):
    #     raise ValueError("intersection_counts, gene_set_sizes, and gene_set_name must have the same length.")

    res = {' ': ['chi2', 'degrees of freedom', 'p-value']}

    for gene_set_name, gene_intersection_count in intersection_counts.items():
        a = gene_intersection_count
        b = total_input_gene_len - a
        c = gene_terms[gene_set_name] - a
        d = gene_count - a - b - c

        if d < 0:
            raise ValueError(
                f"Invalid value for d: {d}. Check the input values for intersection_counts and gene_set_sizes.")

        # 2x2 contingency table
        contingency_table = np.array([[a, b], [c, d]])

        print(f"{gene_set_name}: \n{contingency_table}")
        # sample
        n = contingency_table.sum()
        print(f"n: {n}")

        try:
            chi2_stat, p_value, degrees_of_freedom, expected = chi2_contingency(contingency_table,correction=False)

            if n > 40 and np.all(expected >= 5):
                # n > 40, T ≥ 5, use the basic formula of the chi-square test
                if p_value == 0:
                    p_str = "0"
                elif p_value < 0.0001:
                    p_str = f"{p_value:.4e}"
                else:
                    p_str = f"{p_value:.6f}"
                print(f"{gene_set_name} res：chi = {chi2_stat:.4f}, p value = {p_str}, dof = {degrees_of_freedom}")
                # print(f"{gene_set_name} res：chi = {chi2_stat:.4f}, p value = {p_value:.4e}, dof = {degrees_of_freedom}")
                res[gene_set_name] = [f"{chi2_stat:.4f}", f"{degrees_of_freedom}", f"{p_str}"]
            elif n > 40 and np.any((expected >= 1) & (expected < 5)):
                # n > 40, 1 ≤ T < 5, use the corrected formula for the chi-square test
                chi2_corrected = np.sum((np.abs(contingency_table - expected) - 0.5) ** 2 / expected)
                p_corrected = chi2.sf(chi2_corrected, degrees_of_freedom)
                print(f" {gene_set_name} Continuity-Corrected：chi = {chi2_corrected:.4f}, p value = {p_corrected:.4f}, dof = {degrees_of_freedom}")
                res[gene_set_name] = [f"{chi2_corrected:.4f}", f"{degrees_of_freedom}", f"{p_corrected:.4f}"]
            elif n < 40 or np.any(expected < 1):
                # n < 40, T < 1, use Fisher's exact test
                odds_ratio, p_fisher = fisher_exact(contingency_table)
                print(f"{gene_set_name} Fisher's exact test：p-value = {p_fisher:.4f}")
                res[gene_set_name] = ["", "", f"{p_fisher:.4f}"]

        except ValueError:
            # If the expected frequencies contain 0, negative values, or other anomalies, use Fisher's exact test
            odds_ratio, p_fisher = fisher_exact(contingency_table, alternative='two-sided')
            print(f"{gene_set_name} Fisher's exact test result (chi-square not applicable): "
                  f"odds ratio = {odds_ratio:.4f}, p-value = {p_fisher:.4f}")
            res[' '] = 'p-value'
            res[gene_set_name] = [f"{p_fisher:.4f}"]

    return res