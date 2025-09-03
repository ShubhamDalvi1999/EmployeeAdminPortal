using System.ComponentModel.DataAnnotations;

namespace EmployeeAdminPortal.Models.Entities
{
    public class Employee
    {
        public Guid Id { get; set; }
        public required string Name { get; set; }
        public string Email { get; set; }
        [RegularExpression(@"^(?:\+?[1-9]\d{9,14}|00[1-9]\d{8,14}|\d{10,15})$", ErrorMessage = "Phone number must be 10-15 digits and may start with '+' or '00' for international format.")]
        public string Phone { get; set; }
        public decimal Salary { get; set; }
    }
}
